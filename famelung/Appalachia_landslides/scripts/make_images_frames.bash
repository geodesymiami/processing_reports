#!/usr/bin/env bash
# Insarmaps screenshots of the 8 whole-frame MintPy (GUNW) runs, one color scale (cm/yr).
# Reference moved to a central pixel at the median velocity (MintPy picks different reference pixels); F70 D127 keeps the MintPy reference, as its center is noisy.
set -eo pipefail
SCALE=20
HOST=http://149.165.153.50
SIZE=1200x1200
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
SHOT="$SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers

# project  dataset suffix (frames of a track share a name)  view center lat/lon  reference lat/lon
RUNS="
AppalachiaF19NisarA47  -   34.6413 -83.5867 34.90381 -83.92525
AppalachiaF20NisarA47  -   36.6129 -84.3413 36.53651 -84.29662
AppalachiaF19NisarA119 F19 34.6294 -81.4616 34.73757 -81.34204
AppalachiaF20NisarA119 -   36.6181 -82.2414 36.46458 -81.99188
AppalachiaF70NisarD127 -   36.6653 -83.6825 -        -
AppalachiaF71NisarD127 -   34.6999 -84.2985 34.86940 -83.98768
AppalachiaF70NisarD26  F70 36.6574 -81.5339 36.76989 -81.72181
AppalachiaF71NisarD26  F71 34.6912 -82.3063 34.94867 -82.19544
"
args=()
: > "$OUT/urls_frames.txt"
while read -r project suffix lat lon reflat reflon; do
  [[ -z "$project" ]] && continue
  he5=$(ls "$SCRATCHDIR/$project"/mintpy_gunw_*/*.he5 | grep -v "_F[0-9]*\.he5$" | head -n 1)
  dataset=$(basename "$he5" .he5)
  [[ "$suffix" != "-" ]] && dataset="${dataset}_$suffix"
  url="$HOST/start/$lat/$lon/7.6?flyToDatasetCenter=false&startDataset=$dataset&colorscale=velocity&minScale=-$SCALE&maxScale=$SCALE&background=satellite"
  [[ "$reflat" != "-" ]] && url="$url&refPointLat=$reflat&refPointLon=$reflon"
  echo "$project $url" >> "$OUT/urls_frames.txt"
  args+=("$url" "$OUT/frame_$project.jpg")
done <<< "$RUNS"
$SHOT --wait 40 --size "$SIZE" "${args[@]}"
