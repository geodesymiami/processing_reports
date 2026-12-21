#!/bin/bash
# usage: make_insarmaps_images.bash [TAG ...]   (default: all images of this report)
# 1200x1440 for the 3-column DISP-S1/SAFE/Rerun1 table, square for the 2-column table; one fixed velocity scale per area (+-SCALE cm/yr)
# and one reference point per area, valid and coherent in all its datasets (scripts/common_reference.py; Popocatepetl with --min-coherence 0.7).
# Needs the playwright venv: $SCRATCHDIR/pw_venv, browsers in $SCRATCHDIR/pw_browsers
set -u
SCRATCHDIR=${SCRATCHDIR:-/scratch/05861/tg851601}
REPORT_DIR=$(cd "$(dirname "$0")/.." && pwd)
HOST=http://149.165.153.50
OPTS="flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
declare -A REF=(
  [colima]="refPointLat=19.56713&refPointLon=-103.60903"
  [hawaiipuna]="refPointLat=19.50942&refPointLon=-154.85089"
  [popo]="refPointLat=19.04527&refPointLon=-98.62784"
  [hawaiikilauea]="refPointLat=19.39904&refPointLon=-155.34711" )
# tag  size  view  scale(cm/yr)  dataset
IMAGES="
colima_safe            1200x1440  19.5354/-103.6195/11.9  3     S1_asc_049_dolphin_13-25_3-6_20220112-20260328_N1946W10367_N1962W10367_N1962W10357_N1946W10357
colima_disp            1200x1440  19.5354/-103.6195/11.9  3     S1_asc_049_dispS1_20220112-20260328_N1946W10367_N1961W10367_N1961W10357_N1946W10357
colima_rerun1          1200x1440  19.5354/-103.6195/11.9  3     S1_asc_049_dolphin_100-17-33-3-6_20220112-20260328_N1946W10367_N1962W10367_N1962W10357_N1946W10357
hawaiipuna_safe        1200x1440  19.4799/-154.8750/13.2  4     S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1945W15492_N1951W15492_N1951W15483_N1945W15483
hawaiipuna_disp        1200x1440  19.4799/-154.8750/13.2  4     S1_asc_124_dispS1_20220105-20260327_N1945W15491_N1951W15491_N1951W15483_N1945W15483
hawaiipuna_rerun1      1200x1440  19.4799/-154.8750/13.2  4     S1_asc_124_dolphin_100-13-25-3-6_20220105-20260327_N1945W15492_N1951W15492_N1951W15483_N1945W15483
hawaiipuna_miaplpy     1200x1200  19.4799/-154.8750/13.2  4     S1_asc_124_miaplpy_7-24_20220105-20260327_N1944W15491_N1945W15482_N1952W15484_N1951W15493_Del4DS
hawaiipuna_mintpy      1200x1200  19.4799/-154.8750/13.2  4     S1_asc_124_mintpy_4-16_20220105-20260327_N1965W15517_N1965W15439_N1933W15439_N1933W15517
popo_safe              1200x1440  19.0195/-98.6330/13.1   2.5   S1_desc_143_dolphin_13-25_3-6_20220106-20260328_N1898W09869_N1905W09869_N1905W09858_N1898W09858
popo_disp              1200x1440  19.0195/-98.6330/13.1   2.5   S1_desc_143_dispS1_20220106-20260328_N1899W09869_N1905W09869_N1905W09858_N1899W09858
popo_rerun1            1200x1440  19.0195/-98.6330/13.1   2.5   S1_desc_143_dolphinDispS1Downloaded_100-13-25-3-6_20220106-20260328_N1898W09869_N1905W09869_N1905W09858_N1898W09858
popo_miaplpy           1200x1200  19.0195/-98.6330/13.1   2.5   S1_desc_143_miaplpy_7-24_20220106-20260328_N1905W09857_N1907W09868_N1899W09870_N1897W09858_Del4DS
popo_mintpy            1200x1200  19.0195/-98.6330/13.1   2.5   S1_desc_143_mintpy_4-16_20220106-20260328_N1930W09947_N1930W09783_N1872W09783_N1872W09947
hawaiikilauea_safe     1200x1440  19.3400/-155.2775/12.2  25    S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1928W15536_N1940W15536_N1940W15520_N1928W15520
hawaiikilauea_disp     1200x1440  19.3400/-155.2775/12.2  25    S1_asc_124_dispS1_20220105-20260327_N1928W15535_N1940W15535_N1940W15520_N1928W15520
hawaiikilauea_rerun1   1200x1440  19.3400/-155.2775/12.2  25    S1_asc_124_dolphin_100-13-25-3-6_20220105-20260327_N1928W15536_N1940W15536_N1940W15520_N1928W15520
hawaiikilauea_miaplpy  1200x1200  19.3400/-155.2775/12.2  25    S1_asc_124_miaplpy_7-24_20220105-20260327_N1925W15535_N1928W15519_N1943W15521_N1940W15537_Del4DS
hawaiikilauea_mintpy   1200x1200  19.3400/-155.2775/12.2  25    S1_asc_124_mintpy_4-16_20220105-20260327_N1946W15599_N1946W15507_N1896W15507_N1896W15599
"
tall=()
square=()
rm -f "$REPORT_DIR/images/insarmaps/urls.txt.new"
while read -r tag size view scale name; do
    [[ -z $tag ]] && continue
    [[ $# -gt 0 && " $* " != *" $tag "* ]] && continue
    echo "$tag $HOST/start/$view?startDataset=$name&$OPTS&minScale=-$scale&maxScale=$scale&${REF[${tag%%_*}]}" >> "$REPORT_DIR/images/insarmaps/urls.txt.new"
    [[ $size == 1200x1440 ]] && tall+=("$HOST/start/$view?startDataset=$name&$OPTS&minScale=-$scale&maxScale=$scale&${REF[${tag%%_*}]}" "$REPORT_DIR/images/insarmaps/$tag.jpg")
    [[ $size == 1200x1200 ]] && square+=("$HOST/start/$view?startDataset=$name&$OPTS&minScale=-$scale&maxScale=$scale&${REF[${tag%%_*}]}" "$REPORT_DIR/images/insarmaps/$tag.jpg")
done <<< "$IMAGES"
for size in 1200x1440 1200x1200; do
    [[ $size == 1200x1440 ]] && pairs=("${tall[@]}") || pairs=("${square[@]}")
    [[ ${#pairs[@]} -eq 0 ]] && continue
    $SCRATCHDIR/pw_venv/bin/python -I $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py --size $size --wait 30 "${pairs[@]}"
done
[[ $# -eq 0 ]] && mv "$REPORT_DIR/images/insarmaps/urls.txt.new" "$REPORT_DIR/images/insarmaps/urls.txt"
