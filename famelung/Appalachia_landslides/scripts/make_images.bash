#!/usr/bin/env bash
# Insarmaps screenshots: possible slides (URLs as picked in insarmaps), the HotSprings and PigeonRiverGorge vvfine --stack runs, and the frame run used as stack (small).
# One color scale (cm/yr); each run keeps its own reference point.
# Dataset names come from the insarmaps.log of each project.
set -eo pipefail
SCALE=10
HOST=http://149.165.153.50
SIZE=1200x1200
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers

declare -A VIEW=( [west]="35.9350/-83.0381/12.0" [east]="35.9950/-82.8154/11.4" [a47]="35.8870/-82.9045/11.4" [d127]="35.8870/-82.9045/11.4" )
declare -A PROJECT=( [west]="HotSpringsWestNisarA47" [east]="HotSpringsEastNisarA47" [a47]="PigeonRiverGorgeNisarA47" [d127]="PigeonRiverGorgeNisarD127" )
declare -A IMAGE=( [west]="hotsprings_west" [east]="hotsprings_east" [a47]="pigeonriver_a47" [d127]="pigeonriver_d127" )

args=()
: > "$OUT/urls.txt"
for site in west east a47 d127; do
  log="$SCRATCHDIR/${PROJECT[$site]}/insarmaps.log"
  dataset=$(grep -o "startDataset=[^& ]*" "$log" | tail -n 1 | cut -d= -f2)
  url="$HOST/start/${VIEW[$site]}?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&contours=true&background=satellite"
  echo "$site $url" >> "$OUT/urls.txt"
  args+=("$url" "$OUT/${IMAGE[$site]}.jpg")
done
declare -A SLIDE=(
  [jonesmeadow]="$HOST/start/36.0236/-82.7002/16.6209?startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3588W08300_N3611W08300_N3611W08264_N3588W08264&flyToDatasetCenter=false&colorscale=velocity&pixelSize=10&background=satellite&contours=true&minScale=-$SCALE&maxScale=$SCALE&profile=36.02332%2C-82.70338%2C36.02466%2C-82.70022"
  [delrio]="$HOST/start/35.9189/-82.9800/15.4889?startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3589W08317_N3598W08317_N3598W08291_N3589W08291&flyToDatasetCenter=false&pointLat=35.93283&pointLon=-82.96168&colorscale=velocity&background=satellite&contours=true&minScale=-$SCALE&maxScale=$SCALE&profile=35.92043%2C-82.98905%2C35.92059%2C-82.97946" )
for slide in delrio jonesmeadow; do
  echo "$slide ${SLIDE[$slide]}" >> "$OUT/urls.txt"
  args+=("${SLIDE[$slide]}" "$OUT/slide_$slide.jpg")
done
$SHOT --wait 40 --size "$SIZE" "${args[@]}"

# frame run used as stack, with the dates of the HotSprings runs; reference moved from the frame edge to a central pixel at the median velocity
frame=$(grep -o "startDataset=NISAR_asc_047_dolphin_15_25-25_20-20_20251219-20261015[^& ]*" "$SCRATCHDIR/AppalachiaF20NisarA47/insarmaps.log" | head -n 1 | cut -d= -f2)
url="$HOST/start/36.6204/-84.3444/7.0?flyToDatasetCenter=false&startDataset=$frame&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&background=satellite&refPointLat=36.62583&refPointLon=-84.34382"
echo "frame $url" >> "$OUT/urls.txt"
$SHOT --wait 40 --size 600x600 "$url" "$OUT/frame_a47.jpg"
