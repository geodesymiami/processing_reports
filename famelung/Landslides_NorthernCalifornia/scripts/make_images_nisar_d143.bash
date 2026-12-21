#!/usr/bin/env bash
# Insarmaps screenshots of the NISAR D143 runs (Mendocino National Forest South and North, Osborne Road South): one view and one color scale per site.
# usage: make_images_nisar_d143.bash [TAG ...]   (default: all)
set -eo pipefail
[[ ${1:-} == -h || ${1:-} == --help ]] && { sed -n 2,3p "$0" | sed 's/^# //'; exit 0; }
HOST=http://149.165.153.50
SIZE=1200x1200
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/tools/processing_reports/bin/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
# tag  project  dataset-pattern (window_strides)  view  scale cm/yr  reference point (lat,lon) or - for the default of the run
# Mendocino: one reference point per site (scripts/common_reference.py, coherence >= 0.9 in both runs).
RUNS=(
  "mendocino_south_fine MendocinoNFSouthNisarD143 25-25_6-6 39.3363/-122.8767/10.2 10 39.33624,-122.87685"
  "mendocino_south_vvfine MendocinoNFSouthNisarD143 13-13_1-1 39.3363/-122.8767/10.2 10 39.33624,-122.87685"
  "mendocino_north_s1hw3 MendocinoNFNorthNisarD143 15_7-7_1-1 39.7333/-122.8768/10.3 10 39.73193,-122.87657"
  "mendocino_north_vvfine MendocinoNFNorthNisarD143 13-13_1-1 39.7333/-122.8768/10.3 10 39.73193,-122.87657"
  "osborne_nisar_d143_vvfine OsborneRoadSlideSouthNisarD143 13-13_1-1 39.8250/-123.0441/10.9 5 -" )
args=()
: > "$OUT/urls_nisar_d143.txt"
for run in "${RUNS[@]}"; do
  read -r tag project pattern view scale ref <<< "$run"
  [[ $# -gt 0 && " $* " != *" $tag "* ]] && continue
  dataset=$(grep -o "startDataset=NISAR_desc_143_dolphin_${pattern}_[^& ]*" "$SCRATCHDIR/$project/insarmaps.log" | head -n 1 | cut -d= -f2)
  ref_options=""; [[ $ref != - ]] && ref_options="&refPointLat=${ref%,*}&refPointLon=${ref#*,}"
  url="$HOST/start/$view?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&autoColorScale=false&minScale=-$scale&maxScale=$scale&background=satellite$ref_options"
  echo "$tag $url" >> "$OUT/urls_nisar_d143.txt"
  args+=("$url" "$OUT/$tag.jpg")
done
$SHOT --size $SIZE --wait 40 "${args[@]}"
