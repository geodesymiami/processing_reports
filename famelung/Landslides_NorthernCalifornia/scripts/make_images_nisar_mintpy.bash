#!/usr/bin/env bash
# Insarmaps screenshots of the NISAR MintPy (GUNW) frames A135 F21 and D143 F69: same view, scale (-10 to +10 cm/yr) and reference point.
# usage: make_images_nisar_mintpy.bash
set -eo pipefail
[[ ${1:-} == -h || ${1:-} == --help ]] && { sed -n 2,3p "$0" | sed 's/^# //'; exit 0; }
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
args=()
: > "$OUT/urls_nisar_mintpy.txt"
for run in "ncalif_mintpy_a135 NISAR_asc_135_mintpy_2-2_20251119-20261208" "ncalif_mintpy_d143 NISAR_desc_143_mintpy_2-2_20251027-20261209"; do
  read -r tag dataset <<< "$run"
  url="http://149.165.153.50/start/38.6500/-122.4500/7.6?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&autoColorScale=false&minScale=-10&maxScale=10&background=satellite&refPointLat=38.88763&refPointLon=-122.66355"
  echo "$tag $url" >> "$OUT/urls_nisar_mintpy.txt"
  args+=("$url" "$OUT/$tag.jpg")
done
"$SCRATCHDIR/pw_venv/bin/python" "$MINSAR_HOME/minsar/utils/insarmaps_screenshot.py" --size 1200x1200 --wait 40 "${args[@]}"
