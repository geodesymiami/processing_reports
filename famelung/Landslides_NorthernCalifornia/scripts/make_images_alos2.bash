#!/usr/bin/env bash
set -eo pipefail
# Insarmaps screenshots of the ALOS-2 track 169/170 MintPy runs and the Osborne Road and Paskenta MiaplPy runs, -5 to +5 cm/yr.
# Dataset names come from the insarmaps.log of each project; projects without one are skipped.
SCRATCH=/scratch/05861/tg851601
HOST=http://149.165.153.50
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCH/pw_browsers
SHOT="$SCRATCH/pw_venv/bin/python $SCRATCH/code/minsar/tools/processing_reports/bin/insarmaps_screenshot.py"
SCALE="autoColorScale=false&minScale=-5&maxScale=5"

# tag project view dataset-index (n-th distinct dataset in insarmaps.log)
RUNS=(
  "ncalif_mintpy_d169 ionoNCalif2800Alos2D169 40.5500/-122.9000/7.0 1"
  "ncalif_mintpy_d170 ionoNCalif2800Alos2D170 40.5500/-122.9000/7.0 1"
  "osborne_alos2_d169_swath4 OsborneRoadSlideAlos2D169 39.9375/-123.0363/11.0 1"
  "osborne_alos2_d169_swath5 OsborneRoadSlideAlos2D169 39.9375/-123.0363/11.0 2"
  "paskenta_alos2_d169 PaskentaSlidesAlos2D169 39.9992/-122.6920/10.0 1"
  "paskenta_alos2_d170 PaskentaSlidesAlos2D170 39.9992/-122.6920/10.0 1"
)

args=()
: > "$OUT/urls_alos2.txt"
for run in "${RUNS[@]}"; do
  read -r tag project view index <<< "$run"
  log="$SCRATCH/$project/insarmaps.log"
  [[ -f $log ]] || continue
  dataset=$(grep -o "startDataset=[^& ]*" "$log" | cut -d= -f2 | awk '!seen[$0]++' | sed -n "${index}p" || true)
  [[ -n $dataset ]] || continue
  url="$HOST/start/$view?flyToDatasetCenter=false&startDataset=$dataset&$SCALE"
  echo "$tag $url" >> "$OUT/urls_alos2.txt"
  args+=("$url" "$OUT/$tag.jpg")
done
$SHOT --wait 40 --size 1200x1200 "${args[@]}"
