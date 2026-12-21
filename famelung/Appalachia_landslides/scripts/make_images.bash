#!/usr/bin/env bash
# Insarmaps screenshots of the HotSprings vvfine --stack runs: one color scale (cm/yr), each run with its own view and reference point.
# Dataset names come from the insarmaps.log of each project.
set -eo pipefail
SCALE=10
HOST=http://149.165.153.50
SIZE=1200x1200
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/tools/processing_reports/bin/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers

declare -A VIEW=( [west]="35.9350/-83.0381/12.0" [east]="35.9950/-82.8154/11.4" )
declare -A PROJECT=( [west]="HotSpringsWestNisarA47" [east]="HotSpringsEastNisarA47" )

args=()
: > "$OUT/urls.txt"
for site in west east; do
  log="$SCRATCHDIR/${PROJECT[$site]}/insarmaps.log"
  dataset=$(grep -o "startDataset=[^& ]*" "$log" | tail -n 1 | cut -d= -f2)
  url="$HOST/start/${VIEW[$site]}?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&contours=true&background=satellite"
  echo "$site $url" >> "$OUT/urls.txt"
  args+=("$url" "$OUT/hotsprings_$site.jpg")
done
$SHOT --wait 40 --size "$SIZE" "${args[@]}"
