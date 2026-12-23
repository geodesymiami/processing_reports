#!/usr/bin/env bash
# Reference moved to a central pixel at the median velocity of each run.
set -eo pipefail
if [[ "$1" == "-h" || "$1" == "--help" ]]; then
  cat <<'H'
usage: make_images.bash [-h] [NAME...]

Insarmaps screenshots of the 4 HotSpringsBig runs, one color scale (cm/yr).
a119_square and d127_square are for the 2-column table.

options:
  -h, --help     show this help
  NAME           a47, a119, d127, d127_winter, a119_square, d127_square (default: all)

Examples:
  make_images.bash
  make_images.bash d127 d127_winter
H
  exit 0
fi
SCALE=10
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
AREA=N3564W08331_N3614W08331_N3614W08250_N3564W08250
# name  dataset  reference lat/lon
RUNS="
a47  NISAR_asc_047_dolphin_15-13-13-3-3_20251219-XXXXXXXX_$AREA  35.98883 -82.98195
a119 NISAR_asc_119_dolphin_15-13-13-3-3_20260622-XXXXXXXX_$AREA  35.78173 -82.93145
d127 NISAR_desc_127_dolphin_15-13-13-3-3_20260530-XXXXXXXX_$AREA 35.96612 -82.90354
d127_winter NISAR_desc_127_dolphin_15-13-13-3-3_20251026-20260424_$AREA 35.86717 -82.87430
a119_square NISAR_asc_119_dolphin_15-13-13-3-3_20260622-XXXXXXXX_$AREA  35.78173 -82.93145
d127_square NISAR_desc_127_dolphin_15-13-13-3-3_20260530-XXXXXXXX_$AREA 35.96612 -82.90354
"
: > "$OUT/urls.txt"
pids=()
while read -r name dataset lat lon; do
  [[ -z "$name" ]] && continue
  url="http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&background=satellite&refPointLat=$lat&refPointLon=$lon"
  echo "$name $url" >> "$OUT/urls.txt"
  [[ $# -gt 0 && " $* " != *" $name "* ]] && continue
  size=1200x1440; [[ "$name" == *_square ]] && size=1200x1200
  $SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py "$url" "$OUT/hotspringsbig_$name.jpg" --size $size --wait 50 &
  pids+=($!)
done <<< "$RUNS"
for pid in "${pids[@]}"; do wait "$pid"; done
