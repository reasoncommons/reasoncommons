#!/bin/sh
# Install (or update) the weekly local metrics job on this Mac. Undo: uninstall.sh.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HOME/.local/bin" "$HOME/Library/LaunchAgents"
cp "$here/weekly.sh" "$HOME/.local/bin/reasoncommons-metrics-weekly"
chmod +x "$HOME/.local/bin/reasoncommons-metrics-weekly"
plist="$HOME/Library/LaunchAgents/com.reasoncommons.metrics.plist"
sed "s|HOME_PLACEHOLDER|$HOME|" "$here/com.reasoncommons.metrics.plist" > "$plist"
launchctl bootout "gui/$(id -u)" "$plist" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$plist"
echo "installed: runs Thursdays 10:00; log /tmp/reasoncommons-metrics.log"
