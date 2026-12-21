#!/usr/bin/env bash
# Insarmaps screenshots of the Mendocino National Forest zoom-ins listed in images/insarmaps/urls_mendocino_zoom.txt.
# usage: make_images_mendocino_zoom.bash
set -eo pipefail
[[ ${1:-} == -h || ${1:-} == --help ]] && { sed -n 2,3p "$0" | sed 's/^# //'; exit 0; }
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/tools/processing_reports/bin/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
args=()
while read -r tag url; do
  args+=("$url" "$OUT/$tag.jpg")
done < "$OUT/urls_mendocino_zoom.txt"
$SHOT --size 1200x1200 --wait 40 "${args[@]}"
