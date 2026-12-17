#!/bin/sh
# Weekly local metrics run: collects GitHub traffic with the gh login on this
# Mac (the Actions token cannot read traffic), then commits and pushes to main.
# Uses its own clone so it never touches a working checkout.
# Installed as a launchd agent: see apps/metrics/README.md.
set -eu
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
CLONE="$HOME/.local/share/reasoncommons-metrics"
REPO="https://github.com/reasoncommons/reasoncommons.git"

if [ ! -d "$CLONE/.git" ]; then
  mkdir -p "$(dirname "$CLONE")"
  git clone --quiet --depth 50 "$REPO" "$CLONE"
fi
cd "$CLONE"
git fetch --quiet origin main
git checkout --quiet -B main origin/main

GH_TOKEN="$(gh auth token)" python3 apps/metrics/snapshot.py || echo "some sources failed; committing the rest"

git add docs/metrics
if git diff --cached --quiet; then echo "no changes"; exit 0; fi
git -c user.name="Reason Commons metrics" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
  commit --quiet -m "Metrics snapshot $(date -u +%F) (local, with GitHub traffic)"
git pull --quiet --rebase origin main
git push --quiet origin HEAD:main
echo "pushed"
