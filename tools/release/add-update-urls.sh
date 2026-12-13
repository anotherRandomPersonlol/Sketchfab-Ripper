#!/usr/bin/env bash
# Writes a copy of the userscript with @updateURL and @downloadURL after the @version line.
# Both point to the file of the newest GitHub release, so an install from any release link
# follows new releases. Usage: add-update-urls.sh <in.user.js> <out.user.js>
set -euo pipefail
url='https://github.com/anotherRandomPersonlol/Sketchfab-Ripper/releases/latest/download/Sketchfab-ripper.user.js'
grep -q '^// @version' "$1" || { echo "no @version line in $1"; exit 1; }
awk -v u="$url" '
  /^\/\/ @(updateURL|downloadURL)/ { next }
  { print }
  /^\/\/ @version/ && !done { printf "// @updateURL    %s\n// @downloadURL  %s\n", u, u; done = 1 }
' "$1" > "$2"
