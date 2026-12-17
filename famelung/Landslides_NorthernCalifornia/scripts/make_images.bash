#!/usr/bin/env bash
# Insarmaps screenshots of the landslide runs: one view, one color scale (cm/yr) and one reference point per site.
# Dataset names come from the insarmaps.log of each project; projects without one are skipped.
SCALE=10
HOST=http://149.165.153.50
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/tools/processing_reports/bin/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers

declare -A VIEW=( [boulder]="40.0434/-123.4905/12.5" [graham]="40.6740/-123.7858/11.8021" )
declare -A REFPOINT=( [boulder]="refPointLat=40.07338&refPointLon=-123.52889" [graham]="refPointLat=40.67066&refPointLon=-123.81673" )
declare -A PROJECT=( [boulder]="BoulderCreekSlide" [graham]="GrahamSlide" )
declare -A RUN=( [alos2_d169]="Alos2D169" [alos2_d170]="Alos2D170" [nisar_a135]="NisarA135" [nisar_d71]="NisarD71" )

args=()
: > "$OUT/urls.txt"
for site in boulder graham; do
  for tag in alos2_d169 alos2_d170 nisar_a135 nisar_d71; do
    log="$SCRATCHDIR/${PROJECT[$site]}${RUN[$tag]}/insarmaps.log"
    [[ -f $log ]] || continue
    dataset=$(grep -o "startDataset=[^& ]*" "$log" | head -n 1 | cut -d= -f2)
    url="$HOST/start/${VIEW[$site]}?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&${REFPOINT[$site]}"
    echo "${site}_$tag $url" >> "$OUT/urls.txt"
    args+=("$url" "$OUT/${site}_$tag.jpg")
  done
done
$SHOT --wait 40 "${args[@]}"
