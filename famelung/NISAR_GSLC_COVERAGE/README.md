# NISAR GSLC coverage

Interactive maps of NISAR GSLC frames per region, colored by the number of acquisition dates since 2025-09-01. Updated 2026-12-20. Hover a frame for track, frame, direction, mode, dates and span; "Draw a box" gives an AOI as S:N,W:E.

| Region | Frames | Frames with 20+ dates |
|---|---|---|
| [alaska](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_alaska.html) | 307 | 65 |
| [centralamerica](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_centralamerica.html) | 97 | 4 |
| [conus](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_conus.html) | 827 | 407 |
| [europe](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_europe.html) | 1083 | 166 |
| [galapagos](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_galapagos.html) | 7 | 0 |
| [hawaii](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_hawaii.html) | 29 | 7 |
| [northernandes](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_northernandes.html) | 82 | 20 |
| [seasia](https://geodesymiami.github.io/processing_reports/famelung/NISAR_GSLC_COVERAGE/nisar_gslc_seasia.html) | 641 | 3 |

Frames are colored from 20 dates on 2026-12-19; the threshold rises by one date every 12 days (NISAR repeat cycle), 20 today. Frames with fewer dates are grey. A slider in each map moves the threshold.

Regions: alaska, centralamerica, conus, europe, galapagos, hawaii, northernandes, seasia. Each update overwrites the maps.

Update:

```
nisar_heatmap.py --region all --outdir $MINSAR_HOME/tools/processing_reports/famelung/NISAR_GSLC_COVERAGE
```
