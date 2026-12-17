#!/bin/sh
set -eu
plist="$HOME/Library/LaunchAgents/com.reasoncommons.metrics.plist"
launchctl bootout "gui/$(id -u)" "$plist" 2>/dev/null || true
rm -f "$plist" "$HOME/.local/bin/reasoncommons-metrics-weekly"
rm -rf "$HOME/.local/share/reasoncommons-metrics"
echo "removed"
