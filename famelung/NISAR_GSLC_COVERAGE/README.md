# NISAR GSLC, RSLC and GUNW coverage

Interactive maps of NISAR frames per region, colored by the number of GSLC dates since 2025-09-01 ("Color by" switches between GSLC dates, RSLC dates and GUNW pairs). Updated 2026-12-22. Hover a frame outline for track, frame, direction, mode, GSLC, RSLC dates, GUNW pairs and span; "Draw/plot a box" gives an AOI as S:N,W:E or plots a pasted one; the lower left corner shows the lat/lon under the mouse; click a frame to copy its info, select it and "Create minsar command"; the layer button switches the background map.

| Region | Frames | Frames with 20+ GSLC dates |
|---|---|---|
| [alaska](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_alaska.html) | 307 | 69 |
| [centralamerica](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_centralamerica.html) | 97 | 5 |
| [conus](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_conus.html) | 827 | 424 |
| [europe](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_europe.html) | 1084 | 176 |
| [galapagos](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_galapagos.html) | 7 | 0 |
| [hawaii](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_hawaii.html) | 29 | 7 |
| [northernandes](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_northernandes.html) | 82 | 20 |
| [seasia](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_seasia.html) | 645 | 4 |

Frames are colored from 20 dates on 2026-12-19; the threshold rises by one date every 12 days (NISAR repeat cycle), 20 today. Frames with fewer dates are grey. A slider in each map moves the threshold.

Regions: alaska, centralamerica, conus, europe, galapagos, hawaii, northernandes, seasia. Each update overwrites the maps.

Update:

```
nisar_heatmap.py --region all --outdir $MINSAR_HOME/tools/processing_reports/famelung/NISAR_GSLC_COVERAGE
```
