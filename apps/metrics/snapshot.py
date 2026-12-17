#!/usr/bin/env python3
"""Weekly usage snapshot for the Reason Commons skills.

Writes CSV files under docs/metrics/ (see docs/metrics/README.md):

- github-traffic/clones.csv, views.csv: one row per day, upserted (GitHub keeps 14 days)
- github-traffic/referrers.csv, paths.csv: 14-day totals as of each snapshot date
- skills-sh.csv: all-time install counts on skills.sh as of each snapshot date
- skill-fetches.csv: per-day fetches of the no-install prompt URL, from the
  skill-fetch Worker (apps/metrics/worker); skipped until the Worker is live

Standard library only. GitHub traffic needs a token with push/admin read access
to the repository in GH_TOKEN (or GITHUB_TOKEN); without one it is skipped. Each source is independent:
one failing does not stop the others. Exit code 2 if any source failed.
"""
import csv
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = "reasoncommons/reasoncommons"
# Skill ids on skills.sh are owner/repo/skill. The repo used to be life-itself/reasoncommons.
SKILLS_SH_OWNERS = ("reasoncommons/", "life-itself/reasoncommons/")
SKILLS_SH_QUERIES = ("reasoncommons", "reasoncommons/reasoncommons", "ltp", "tree-render")
WORKER_STATS_URL = "https://reasoncommons.com/raw/_stats.json"

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "metrics"
TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()  # UTC, like GitHub and the Worker
UA = "reasoncommons-metrics-snapshot"


def fetch_json(url, token=None):
    headers = {"User-Agent": UA, "Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
        headers["Accept"] = "application/vnd.github+json"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def read_rows(path):
    if not path.exists():
        return []
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write_rows(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def upsert(path, fields, key_fields, new_rows):
    """Merge new_rows into the CSV, replacing rows with the same key. Sorted by key."""
    rows = {tuple(r[k] for k in key_fields): r for r in read_rows(path)}
    for r in new_rows:
        rows[tuple(str(r[k]) for k in key_fields)] = {k: r[k] for k in fields}
    write_rows(path, fields, [rows[k] for k in sorted(rows)])
    return len(new_rows)


def github_traffic():
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        # Expected in Actions until a METRICS_TOKEN secret exists; the weekly local job covers it.
        print("github-traffic: no token, skipped")
        return 0
    base = f"https://api.github.com/repos/{REPO}/traffic"
    d = OUT / "github-traffic"
    n = 0
    for kind in ("clones", "views"):
        data = fetch_json(f"{base}/{kind}", token)
        rows = [
            {"date": x["timestamp"][:10], "count": x["count"], "uniques": x["uniques"]}
            for x in data[kind]
        ]
        n += upsert(d / f"{kind}.csv", ["date", "count", "uniques"], ["date"], rows)
    refs = fetch_json(f"{base}/popular/referrers", token)
    n += upsert(
        d / "referrers.csv",
        ["snapshot_date", "referrer", "count", "uniques"],
        ["snapshot_date", "referrer"],
        [{"snapshot_date": TODAY, **{k: x[k] for k in ("referrer", "count", "uniques")}} for x in refs],
    )
    paths = fetch_json(f"{base}/popular/paths", token)
    n += upsert(
        d / "paths.csv",
        ["snapshot_date", "path", "count", "uniques"],
        ["snapshot_date", "path"],
        [{"snapshot_date": TODAY, **{k: x[k] for k in ("path", "count", "uniques")}} for x in paths],
    )
    return n


def skills_sh():
    found = {}
    for q in SKILLS_SH_QUERIES:
        url = "https://www.skills.sh/api/search?" + urllib.parse.urlencode({"q": q, "limit": 100})
        for s in fetch_json(url).get("skills", []):
            if s["id"].startswith(SKILLS_SH_OWNERS):
                found[s["id"]] = s["installs"]
    rows = [{"snapshot_date": TODAY, "skill_id": k, "installs": v} for k, v in found.items()]
    return upsert(
        OUT / "skills-sh.csv",
        ["snapshot_date", "skill_id", "installs"],
        ["snapshot_date", "skill_id"],
        rows,
    )


def skill_fetches():
    try:
        data = fetch_json(WORKER_STATS_URL)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("skill-fetches: Worker not live yet (404), skipped")
            return 0
        raise
    rows = [
        {"date": r["date"], "path": r["path"], "agent": r["agent"], "count": r["count"]}
        for r in data["rows"]
    ]
    return upsert(
        OUT / "skill-fetches.csv",
        ["date", "path", "agent", "count"],
        ["date", "path", "agent"],
        rows,
    )


def main():
    failed = []
    for name, fn in (("github-traffic", github_traffic), ("skills-sh", skills_sh), ("skill-fetches", skill_fetches)):
        try:
            print(f"{name}: {fn()} rows")
        except Exception as e:  # keep going: one source must not block the rest
            failed.append(name)
            print(f"{name}: FAILED: {e}", file=sys.stderr)
    if failed:
        print(f"failed sources: {', '.join(failed)}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
