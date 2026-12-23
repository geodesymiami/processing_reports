#!/usr/bin/env bash
# Portrait versions of the whole-frame images of Appalachia_landslides, with the same URLs.
set -eo pipefail
if [[ "$1" == "-h" || "$1" == "--help" ]]; then
  cat <<'H'
usage: make_images_overlap.bash [-h]

Insarmaps screenshots of the 6 frames of the three largest overlap areas.

options:
  -h, --help     show this help

Examples:
  make_images_overlap.bash
H
  exit 0
fi
OUT="$(cd "$(dirname "$0")/.." && pwd)/images/insarmaps"
URLS="$OUT/../../../Appalachia_landslides/images/insarmaps/urls_frames_repaired.txt"
export PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers
pids=()
for frame in F20NisarA47 F70NisarD127 F20NisarA119 F70NisarD26 F19NisarA47 F71NisarD127; do
  url=$(awk -v p="Appalachia$frame" '$1 == p {print $2}' "$URLS")
  $SCRATCHDIR/pw_venv/bin/python $MINSAR_HOME/minsar/utils/insarmaps_screenshot.py "$url" "$OUT/overlap_$frame.jpg" --size 1200x1440 --wait 50 &
  pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
