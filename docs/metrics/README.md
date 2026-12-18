# Usage metrics

How many people use the Reason Commons skills, collected automatically each week. Page views on the site are in Google Analytics (Flowershow, `website/config.json`); this folder is everything else.

## What is collected

| File | What it is | Source | Read it as |
|------|-----------|--------|-----------|
| `skills-sh.csv` | All-time installs per skill, as of each snapshot date | [skills.sh](https://skills.sh) search API, fed by `npx skills add` | Weekly installs = difference between two snapshot dates |
| `skill-fetches.csv` | Fetches of the no-install "try it" prompt URL, per day, file and agent family (claude, chatgpt, curl…) | Worker at `reasoncommons.com/raw/` (`apps/metrics/worker`) | A rough signal of people trying the skill without installing it. Bots and link previews count too, and anyone can inflate it, so watch the trend |
| `github-traffic/clones.csv`, `views.csv` | Clones and repository page views per day, with unique counts | GitHub traffic API (keeps 14 days, so we keep the history) | Clones are noisy: CI, Flowershow syncs and our own machines count too. Watch the trend, not the number |
| `github-traffic/referrers.csv`, `paths.csv` | Top referrers and pages over the 14 days before each snapshot | GitHub traffic API | Where repository visitors come from |

Nothing here identifies a person. The Worker stores no IP address, cookie or full user agent, only a coarse agent family; Cloudflare's own request logs are outside our control, as for any site behind it. The skills themselves send nothing: no telemetry, by decision.

## How it runs

`.github/workflows/metrics-snapshot.yml` runs `apps/metrics/snapshot.py` every Monday and commits changes here. GitHub traffic comes from a weekly local job instead (see caveats). Run either by hand: the Actions tab (Run workflow), or locally:

```sh
GH_TOKEN=$(gh auth token) python3 apps/metrics/snapshot.py
```

Each source is independent: if one fails the others are still recorded and the run is marked failed.

## Status and caveats

- GitHub traffic needs a token with Administration read on the repository, which the Actions token lacks. It is collected by a weekly launchd job on Rufus's Mac (`apps/metrics/local/`, Thursdays) using his `gh` login; the Monday Action skips it. GitHub keeps 14 days, so a missed week loses nothing; two in a row lose the oldest days. A `METRICS_TOKEN` repository secret (fine-grained, this repository, Administration read) would let the Action collect it instead.
- skills.sh lists a skill in its search only once it passes its own threshold. `reasoncommons/reasoncommons/ltp` appeared by 2026-12-17 (ltp-v2 has since been folded into ltp). The `life-itself/reasoncommons/*` ids are from before the repository moved.
- `skill-fetches.csv`: the Worker went live on 2026-12-18 (Cloudflare account that holds the reasoncommons.com zone, deployed with `wrangler login`) and the "try it" prompts point at `https://reasoncommons.com/raw/skills/ltp/SKILL.md`. A few hits on 2026-12-18 are our own deploy tests. Redeploy or undo: `apps/metrics/README.md`. Counts can undercount slightly under concurrent hits (KV read-modify-write), and stop increasing above about 1,000 a day on the free plan, while serving carries on. Daily counts expire from KV after 90 days; the weekly snapshot keeps them here. `/raw/_stats.json` is cached for an hour.
