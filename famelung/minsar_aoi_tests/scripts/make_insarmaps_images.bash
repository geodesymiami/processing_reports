#!/bin/bash
# usage: make_insarmaps_images.bash [TAG ...]   (default: all images of this report)
# Needs the playwright venv: $SCRATCHDIR/pw_venv, browsers in $SCRATCHDIR/pw_browsers
set -u
SCRATCHDIR=${SCRATCHDIR:-/scratch/05861/tg851601}
REPORT_DIR=$(cd "$(dirname "$0")/.." && pwd)
HOST=http://149.165.153.50
OPTS="flyToDatasetCenter=false"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
# tag  view  dataset
IMAGES="
alcedo2018_mintpy_caldera_aoi    -0.4485/-91.1381/10.1  S1_desc_128_mintpy_4-16_20181005-20181110_S0019W09155_S0019W09072_S0071W09072_S0071W09155
alcedo2018_mintpy_isabela_aoi    -0.4774/-91.5314/8.5   S1_desc_128_mintpy_4-16_20181005-20181110_N0042W09245_N0042W09062_S0137W09062_S0137W09245
alcedo2018_mintpy_volcano_subset -0.4244/-91.1196/10.3  S1_desc_128_mintpy_4-16_20181005-20181110_S0017W09137_S0017W09087_S0068W09087_S0068W09137
alcedo2018_miaplpy_caldera       -0.4227/-91.1201/12.4  S1_desc_128_miaplpy_7-24_20181005-20181110_S0038W09106_S0036W09116_S0046W09118_S0048W09108_Del4DS
ncalif_mintpy_one_swath          40.5565/-123.4940/7.2  ALOS2_desc_170_mintpy_112-20_20181008-20181217_N4220W12430_N4220W12269_N3891W12269_N3891W12430
ncalif_mintpy_all_swaths         40.5357/-123.4505/7.0  ALOS2_desc_170_mintpy_112-20_20181008-20181217_N4239W12588_N4239W12102_N3868W12102_N3868W12588
ncalif_mintpy_subset             40.0617/-123.4987/11.0 ALOS2_desc_170_mintpy_112-20_20181008-20181217_N4018W12366_N4018W12334_N3994W12334_N3994W12366
qqAlcedo_miaplpy                 -0.4225/-91.1200/12.4  S1_desc_128_miaplpy_7-24_20260426-20260807_S0036W09118_S0036W09106_S0048W09106_S0048W09118
qqCerroAzul_miaplpy              -0.9270/-91.3999/13.1  S1_desc_128_miaplpy_7-24_20260426-20260807_S0089W09143_S0089W09137_S0096W09137_S0096W09143
qqGalapagos_mintpy               -0.4436/-91.2742/8.7   S1_desc_128_mintpy_5-20_20260426-20260807_N0030W09189_N0030W09065_S0119W09065_S0119W09189
"
pairs=()
while read -r tag view name; do
    [[ -z $tag ]] && continue
    [[ $# -gt 0 && " $* " != *" $tag "* ]] && continue
    pairs+=("$HOST/start/$view?startDataset=$name&$OPTS" "$REPORT_DIR/images/insarmaps/$tag.jpg")
done <<< "$IMAGES"
$SCRATCHDIR/pw_venv/bin/python -I $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py --wait 30 "${pairs[@]}"
