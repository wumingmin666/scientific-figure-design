#!/bin/sh
set -eu

illustrator="unavailable"
path=""
for candidate in "/Applications/Adobe Illustrator 2026/Adobe Illustrator.app" "/Applications/Adobe Illustrator 2025/Adobe Illustrator.app" "/Applications/Adobe Illustrator 2024/Adobe Illustrator.app"; do
  if [ -d "$candidate" ]; then
    illustrator="detected"
    path="$candidate"
    break
  fi
done

python_path=""
if command -v python3 >/dev/null 2>&1; then
  python_path=$(command -v python3)
fi

printf '{"platform":"macos","illustrator_applescript":"%s","illustrator_path":"%s","python":"%s","notes":["Read-only discovery only. Illustrator was not launched and no smoke test was run."]}\n' "$illustrator" "$path" "$python_path"
