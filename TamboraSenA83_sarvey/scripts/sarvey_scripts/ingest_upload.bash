#!/bin/bash
# usage: ingest_upload.bash TAG H5NAME   (runs sarvey2insarmaps + uploads outputs_TAG/pic)
set -u
cd /scratch/05861/tg851601/TamboraSenA83/sarvey
export SCRATCHDIR=/scratch/05861/tg851601 MINSAR_HOME=/scratch/05861/tg851601/code/minsar
source $MINSAR_HOME/setup/environment.bash >/dev/null 2>&1
tag=$1; h5=$2
sarvey2insarmaps.py outputs_$tag/$h5 --config-json config_$tag.json > sarvey2insarmaps_$tag.out 2>&1; e1=$?
cp config_$tag.json outputs_$tag/pic/
(cd .. && upload_data_products.py sarvey/outputs_$tag/pic) > upload_pic_$tag.out 2>&1; e2=$?
echo "$tag ingest=$e1 upload=$e2 $(grep -o 'startDataset=[^ ]*' sarvey2insarmaps_$tag.out | head -1)"
