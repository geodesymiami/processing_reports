#!/usr/bin/env bash
# Insarmaps screenshots of the landslide runs, one fixed color scale (cm/yr) and one view per site.
SCALE=5
HOST=http://149.165.153.50
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/tools/processing_reports/bin/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers

declare -A VIEW=( [boulder]="40.0600/-123.5000/11.7" [graham]="40.7000/-123.8450/11.2" )
declare -A BOX=( [boulder]="N3999W12359_N4013W12359_N4013W12341_N3999W12341" [graham]="N4060W12397_N4080W12397_N4080W12372_N4060W12372" )
declare -A ALOS2=(
  [boulder]="ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4015W12363_N4015W12338_N3997W12338_N3997W12363"
  [graham]="ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4081W12388_N4081W12368_N4058W12368_N4058W12388" )

url() { echo "$HOST/start/${VIEW[$1]}?flyToDatasetCenter=false&startDataset=$2&autoColorScale=false&minScale=-$SCALE&maxScale=$SCALE"; }

args=()
for site in boulder graham; do
  b=${BOX[$site]}
  args+=("$(url $site ${ALOS2[$site]})" "$OUT/${site}_alos2_d169.jpg")
  args+=("$(url $site NISAR_desc_071_dolphin_25-25_6-6_20251022-20260102_$b)" "$OUT/${site}_nisar_d71_2025.jpg")
  args+=("$(url $site NISAR_desc_071_dolphin_25-25_6-6_20260619-XXXXXXXX_$b)" "$OUT/${site}_nisar_d71_2026.jpg")
  args+=("$(url $site NISAR_asc_135_dolphin_25-25_6-6_20251119-20260106_$b)" "$OUT/${site}_nisar_a135_2025.jpg")
  args+=("$(url $site NISAR_asc_135_dolphin_25-25_6-6_20260623-XXXXXXXX_$b)" "$OUT/${site}_nisar_a135_2026.jpg")
done
$SHOT --wait 40 "${args[@]}"
