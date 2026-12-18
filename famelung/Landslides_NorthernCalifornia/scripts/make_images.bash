#!/usr/bin/env bash
# Insarmaps screenshots of the Boulder Creek and Graham runs: one view, one color scale (cm/yr) and one reference point per site.
# Dataset names come from the insarmaps.log of each project; projects without one are skipped.
set -eo pipefail
SCALE=10
HOST=http://149.165.153.50
SIZE=1200x1440
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/tools/processing_reports/bin/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers

declare -A VIEW=( [boulder]="40.0443/-123.4697/12.6786" [graham]="40.6773/-123.7831/12.3595" )
declare -A POINTS=(
  [boulder]="refPointLat=40.07418&refPointLon=-123.48395&background=satellite"
  [graham]="refPointLat=40.67066&refPointLon=-123.81673&pixelSize=4.6" )
declare -A PROJECT=( [boulder]="BoulderCreekSlide" [graham]="GrahamSlide" )
declare -A EARLY=( [boulder]="BoulderCreekSlideEarly" [graham]="GrahamSlideEarly" )
# tag project-prefix-kind suffix
RUNS=( "alos2_d169 long Alos2D169" "nisar_a135_2026 long NisarA135" "nisar_d71_2026 long NisarD71"
       "nisar_a135_2025 early NisarA135" "nisar_d71_2025 early NisarD71" )

args=()
: > "$OUT/urls.txt"
for site in boulder graham; do
  for run in "${RUNS[@]}"; do
    read -r tag kind suffix <<< "$run"
    prefix=${PROJECT[$site]}; [[ $kind == early ]] && prefix=${EARLY[$site]}
    log="$SCRATCHDIR/$prefix$suffix/insarmaps.log"
    [[ -f $log ]] || continue
    dataset=$(grep -o "startDataset=[^& ]*" "$log" | head -n 1 | cut -d= -f2)
    [[ -n $dataset ]] || continue
    url="$HOST/start/${VIEW[$site]}?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&contours=true&${POINTS[$site]}"
    echo "${site}_$tag $url" >> "$OUT/urls.txt"
    args+=("$url" "$OUT/${site}_$tag.jpg")
  done
done
$SHOT --wait 40 --size "$SIZE" "${args[@]}"
