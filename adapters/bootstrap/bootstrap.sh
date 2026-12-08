#!/bin/sh
set -eu

if [ "$#" -lt 1 ]; then
  echo "usage: bootstrap.sh PROJECT_ROOT [native|mcp]" >&2
  exit 2
fi
project_root=$1
mode=${2:-native}
case "$mode" in native|mcp) ;; *) echo "mode must be native or mcp" >&2; exit 2 ;; esac
mkdir -p "$project_root"
config="$project_root/.scientific-figure-adapter.json"
if [ -e "$config" ]; then
  echo "configuration already exists: $config" >&2
  exit 3
fi
doctor=$("$(dirname "$0")/doctor.sh")
timestamp=$(date -u +%Y-%m-%dT%H:%M:%SZ)
printf '{"schema_version":"1.0.0","mode":"%s","platform":"macos","runner":"../native/macos/run-illustrator.applescript","engine":"../engine/main.jsx","initialized_at":"%s","smoke_test":"not_run","doctor":%s}\n' "$mode" "$timestamp" "$doctor" > "$config"
printf '%s\n' "$config"
