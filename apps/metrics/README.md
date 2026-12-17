# Metrics

Code that collects usage metrics. The data and how to read it: [docs/metrics/README.md](../../docs/metrics/README.md).

- `snapshot.py`: weekly snapshot (GitHub traffic, skills.sh installs, Worker counts) into `docs/metrics/`. Standard library only. Run by `.github/workflows/metrics-snapshot.yml`.
- `local/`: weekly launchd job for Rufus's Mac that collects GitHub traffic with his `gh` login (the Actions token cannot read traffic), in its own clone, and pushes to `main`. Install with `sh apps/metrics/local/install.sh`; remove with `sh apps/metrics/local/uninstall.sh`. Log: `/tmp/reasoncommons-metrics.log`.
- `worker/`: Cloudflare Worker on `reasoncommons.com/raw/*`. Serves `skills/**` from this repository's `main` branch (cached 5 minutes) and counts GET requests per day, path and agent family in KV. `/raw/_stats.json` returns the counts publicly; they contain nothing personal.

## Test the Worker locally

```sh
cd apps/metrics/worker
wrangler dev --local --port 8799
curl -A Claude-User localhost:8799/raw/skills/ltp-v2/SKILL.md
curl localhost:8799/raw/_stats.json
```

## Deploy the Worker (once)

Needs a Cloudflare API token for the account that holds the `reasoncommons.com` zone, with Workers Scripts edit, Workers KV edit and Workers Routes edit on that zone, stored in the secrets repo as `CLOUDFLARE_REASONCOMMONS_WORKERS_API_TOKEN` (see the secrets skill).

```sh
cd apps/metrics/worker
dotenvx run --quiet --strict -f ~/src/rufuspollock/secrets/.env -- sh -c 'CLOUDFLARE_API_TOKEN=$CLOUDFLARE_REASONCOMMONS_WORKERS_API_TOKEN wrangler kv namespace create COUNTS'
# paste the id into wrangler.toml, commit, then:
dotenvx run --quiet --strict -f ~/src/rufuspollock/secrets/.env -- sh -c 'CLOUDFLARE_API_TOKEN=$CLOUDFLARE_REASONCOMMONS_WORKERS_API_TOKEN wrangler deploy'
curl -sI https://reasoncommons.com/raw/skills/ltp-v2/SKILL.md
```

The route only claims `/raw/*`; the rest of the site stays on Flowershow. To undo: `wrangler delete` (removes the route and the Worker). Then switch the "try it" prompts in `website/skills/README.md`, `website/skills/install/README.md`, `website/README.md`, `website/question-trees/index.md` and `skills/README.md` to the new URL.
