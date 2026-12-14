#!/bin/bash
# Copy configs, helper scripts and SARvey velocity plots (as JPG) from TamboraSenA83 into this report.
set -u
SCRATCHDIR=${SCRATCHDIR:-/scratch/05861/tg851601}
REPORT_DIR=$(cd "$(dirname "$0")/.." && pwd)
PROJ=$SCRATCHDIR/TamboraSenA83
PY=${MINSAR_HOME:-$SCRATCHDIR/code/minsar}/tools/miniforge3/envs/minsar/bin/python
mkdir -p $REPORT_DIR/configs $REPORT_DIR/images/velocity $REPORT_DIR/scripts/sarvey_scripts
cp $PROJ/sarvey/config_small_*.json $PROJ/sarvey/config_large_*.json $REPORT_DIR/configs/
cp $PROJ/sarvey_scripts/* $REPORT_DIR/scripts/sarvey_scripts/
for d in $PROJ/sarvey/outputs_small_* $PROJ/sarvey/outputs_large_*; do
    tag=${d##*/outputs_}
    png=$(ls $d/pic/step_4_*velocity*.png 2>/dev/null | head -1)
    [[ -z $png ]] && png=$d/pic/step_2_estimation_velocity.png
    [[ -f $png ]] || continue
    $PY -I -c "import sys; from PIL import Image; im = Image.open(sys.argv[1]).convert('RGB'); im.thumbnail((1400, 1400)); im.save(sys.argv[2], quality=85)" $png $REPORT_DIR/images/velocity/$tag.jpg
done
