#!/usr/bin/env bash
# Insarmaps screenshots of the 8 whole-frame MintPy (GUNW) runs with the October ionosphere screen repaired, same color scale as make_images_frames.bash (cm/yr).
# Reference moved to a central pixel at the median velocity of each run.
set -eo pipefail
if [[ "$1" == "-h" || "$1" == "--help" ]]; then
  cat <<'H'
usage: make_images_frames_repaired.bash [-h]

Insarmaps screenshots of the 8 whole-frame MintPy runs with the October ionosphere screen repaired.

options:
  -h, --help     show this help

Examples:
  make_images_frames_repaired.bash
H
  exit 0
fi
SCALE=20
HOST=http://149.165.153.50
SIZE=1200x1200
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers

# project  dataset  view center lat/lon  reference lat/lon
RUNS="
AppalachiaF19NisarA47  NISAR_asc_047_mintpy_2-2_20260617-20261214_repaired      34.6413 -83.5867 34.72317 -83.43317
AppalachiaF20NisarA47  NISAR_asc_047_mintpy_2-2_20251219-20261214_repaired      36.6129 -84.3413 36.67315 -84.39888
AppalachiaF19NisarA119 NISAR_asc_119_mintpy_2-2_20260622-20261207_repaired_F19  34.6294 -81.4616 34.57541 -81.30004
AppalachiaF20NisarA119 NISAR_asc_119_mintpy_2-2_20260622-20261207_repaired      36.6181 -82.2414 36.57660 -82.18656
AppalachiaF70NisarD127 NISAR_desc_127_mintpy_2-2_20260530-20261208_repaired     36.6653 -83.6825 36.67515 -83.53890
AppalachiaF71NisarD127 NISAR_desc_127_mintpy_2-2_20260623-20261208_repaired     34.6999 -84.2985 34.89120 -84.71505
AppalachiaF70NisarD26  NISAR_desc_026_mintpy_2-2_20260628-20261213_repaired_F70 36.6574 -81.5339 37.00321 -81.33179
AppalachiaF71NisarD26  NISAR_desc_026_mintpy_2-2_20260628-20261213_repaired_F71 34.6912 -82.3063 34.85704 -81.85066
"
: > "$OUT/urls_frames_repaired.txt"
pids=()
while read -r project dataset lat lon reflat reflon; do
  [[ -z "$project" ]] && continue
  url="$HOST/start/$lat/$lon/7.6?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&background=satellite&refPointLat=$reflat&refPointLon=$reflon"
  echo "$project $url" >> "$OUT/urls_frames_repaired.txt"
  $SHOT --wait 45 --size "$SIZE" "$url" "$OUT/frame_repaired_$project.jpg" &
  pids+=($!)
done <<< "$RUNS"
for pid in "${pids[@]}"; do wait "$pid"; done
