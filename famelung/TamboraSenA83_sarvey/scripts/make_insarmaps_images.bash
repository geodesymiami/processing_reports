#!/bin/bash
# usage: make_insarmaps_images.bash [TAG ...]   (default: all TamboraSenA83/sarvey/sarvey2insarmaps_*.out)
# Needs the playwright venv: $SCRATCHDIR/pw_venv, browsers in $SCRATCHDIR/pw_browsers
set -u
SCRATCHDIR=${SCRATCHDIR:-/scratch/05861/tg851601}
REPORT_DIR=$(cd "$(dirname "$0")/.." && pwd)
SARVEY_DIR=$SCRATCHDIR/TamboraSenA83/sarvey
HOST=http://149.165.153.50
OPTS="flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
if [[ $# -eq 0 ]]; then
    set -- $(cd $SARVEY_DIR && ls sarvey2insarmaps_*.out | sed 's/^sarvey2insarmaps_//; s/\.out$//')
fi
pairs=()
for tag in "$@"; do
    name=$(grep -o 'startDataset=[^ &]*' $SARVEY_DIR/sarvey2insarmaps_$tag.out | head -1 | cut -d= -f2)
    [[ -z $name ]] && { echo "no dataset name: $tag"; continue; }
    case $tag in
        small_*) view=-8.2385/117.9760/14.1 ;;
        large_*) view=-8.2455/117.9935/13.1 ;;
    esac
    pairs+=("$HOST/start/$view?startDataset=$name&$OPTS" "$REPORT_DIR/images/insarmaps/$tag.jpg")
done
$SCRATCHDIR/pw_venv/bin/python -I $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py --wait 30 "${pairs[@]}"
