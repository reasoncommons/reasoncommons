# Metrics

Code that collects usage metrics. The data and how to read it: [docs/metrics/README.md](../../docs/metrics/README.md).

- `snapshot.py`: weekly snapshot (GitHub traffic, skills.sh installs, Worker counts) into `docs/metrics/`. Standard library only. Run by `.github/workflows/metrics-snapshot.yml`.
- `local/`: weekly launchd job for Rufus's Mac that collects GitHub traffic with his `gh` login (the Actions token cannot read traffic), in its own clone, and pushes to `main`. Install with `sh apps/metrics/local/install.sh`; remove with `sh apps/metrics/local/uninstall.sh`. Log: `/tmp/reasoncommons-metrics.log`.
- `worker/`: Cloudflare Worker on `reasoncommons.com/raw/*`. Serves `skills/**` from this repository's `main` branch (cached 5 minutes) and counts GET requests per day, path and agent family in KV. `/raw/_stats.json` returns the counts publicly; they contain nothing personal.

## Test the Worker locally

```sh
cd apps/metrics/worker
wrangler dev --local --port 8799
curl -A Claude-User localhost:8799/raw/skills/ltp/SKILL.md
curl localhost:8799/raw/_stats.json
```

## Deploy the Worker

Live since 2026-12-18 on the Cloudflare account that holds the `reasoncommons.com` zone; the KV namespace id is in `wrangler.toml`. Log in once per machine with a browser sign-in (no API token to store), limited to what the Worker needs:

```sh
wrangler login --scopes account:read user:read workers:write workers_kv:write workers_routes:write workers_scripts:write zone:read
cd apps/metrics/worker && wrangler deploy
curl -sI https://reasoncommons.com/raw/skills/ltp/SKILL.md
```

The route only claims `/raw/*`; the rest of the site stays on Flowershow. To undo: `wrangler delete` (removes the route and the Worker), then point the "try it" prompts back at raw.githubusercontent.com.
