#!/usr/bin/env bash
# Insarmaps screenshots of the BoulderCreekSmallSlide MiaplPy sweep: same view, -5 to +5 cm/yr, common reference point.
# usage: make_images.bash RUN [RUN ...]   (RUN: <ministack>-<azimuthWindow>-<rangeWindow>, e.g. 10-25-7)
set -eo pipefail
[[ $# -eq 0 || $1 == -h || $1 == --help ]] && { sed -n 2,3p "$0" | sed 's/^# //'; exit 0; }
SCRATCH=/scratch/05861/tg851601
PROJECT=$SCRATCH/BoulderCreekSmallSlideAlos2D169
HOST=http://149.165.153.50
VIEW=40.0500/-123.4600/12.9
OPTIONS="flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite"
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCH/pw_browsers
args=()
for run in "$@"; do
  dataset=$(grep -o "startDataset=[^& ]*" "$PROJECT/insarmaps_${run}.log" | cut -d= -f2 | tail -1)
  url="$HOST/start/$VIEW?startDataset=$dataset&$OPTIONS"
  sed -i "/^$run /d" "$OUT/urls.txt" 2>/dev/null || true
  echo "$run $url" >> "$OUT/urls.txt"
  args+=("$url" "$OUT/$run.jpg")
done
$SCRATCH/pw_venv/bin/python $SCRATCH/code/minsar/tools/processing_reports/bin/insarmaps_screenshot.py --size 1200x1440 --wait 40 "${args[@]}"
