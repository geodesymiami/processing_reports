# NISAR GSLC coverage

Interactive maps of NISAR GSLC frames per region, colored by the number of acquisition dates since 2025-09-01. Hover a frame for track, frame, direction, mode, dates and span.

Maps (with GitHub Pages on): https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/

Frames are colored from 26 dates on 2026-12-19; the threshold rises by one date every 12 days (NISAR repeat cycle). Frames with fewer dates are grey.

Regions: alaska, centralamerica, conus, europe, galapagos, global, hawaii, northernandes, seasia. Each update overwrites the pages.

Update:

```
nisar_heatmap.py --region all --outdir $MINSAR_HOME/tools/processing_reports/famelung/NISAR_GSLC_COVERAGE
```
