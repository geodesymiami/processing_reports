# Kīlauea: NISAR, DISP-S1 and Sentinel-1 MintPy, April to December 2026

## Summary

Ascending, descending, vertical and horizontal time series of the area south of the Kīlauea summit (19.28 to 19.40 N, 155.355 to 155.200 W) from April to December 2026, made in three ways: NISAR GUNW with MintPy, OPERA DISP-S1, and Sentinel-1 with `minsarApp.bash` and MintPy.

## Conclusion

DISP-S1 and Sentinel-1 MintPy agree: vertical and horizontal velocities have a correlation of 0.9 and differ by 1.1 to 1.3 cm/yr. NISAR does not agree with either (correlation 0.2 to 0.4) and should not be interpreted yet. Both Sentinel-1 results show subsidence of about 6 cm/yr just south of the caldera.

## Data

| | NISAR | DISP-S1 | Sentinel-1 MintPy |
|---|---|---|---|
| Ascending | A151, 2026-04-25 to 2026-12-21, 20 dates | A124, 2026-04-14 to 2026-11-29, 40 dates | A124, 2026-04-14 to 2026-12-11, 47 dates |
| Descending | D72, 2026-04-20 to 2026-12-16, 18 dates | D87, 2026-04-17 to 2026-11-20, 35 dates | D87, 2026-04-17 to 2026-12-14, 42 dates |
| Vertical, horizontal | 2026-04-20 to 2026-12-16, 18 dates | 2026-04-17 to 2026-11-20, 35 dates | 2026-04-17 to 2026-12-08, 41 dates |
| Corrections in MintPy | ionosphere, ERA5, linear ramp, DEM error | none, OPERA product as delivered | ERA5, DEM error |
| Area with data | 100% | 87% | 78% |

NISAR looks to the left and Sentinel-1 to the right, so their line-of-sight maps are not expected to be the same. Vertical and horizontal can be compared directly.

## Vertical displacement and vectors along A–A′

The maps show the vertical displacement, up positive, over the full period of each data set, scale -5 to +5 cm, reference point 19.359, -155.353 (marker). The arrows below each map show the vertical and east-west displacement along A–A′ (19.350 N, 155.363 W to 19.352 N, 155.200 W) on the topography. The arrow scale differs: 5 cm for DISP-S1, 2 cm for NISAR and Sentinel-1 MintPy. Click to open in insarmaps.

| NISAR | DISP-S1 | Sentinel-1 MintPy |
|---|---|---|
| [![](images/insarmaps/nisar_vectors.jpg)](http://149.165.153.50/start/19.3424/-155.2826/11.9515?startDataset=NISAR_vert_072_151_mintpy_1-1_20260420-20261216_N1928W15536_N1940W15536_N1940W15520_N1928W15520&flyToDatasetCenter=false&refPointLat=19.35890&refPointLon=-155.35300&colorscale=displacement&pixelSize=7&background=satellite&contours=true&minScale=-5&maxScale=5&profile=19.34980%2C-155.36334%2C19.35214%2C-155.20036) | [![](images/insarmaps/disps1_vectors.jpg)](http://149.165.153.50/start/19.3424/-155.2826/11.9515?startDataset=S1_vert_087_124_disps1_20260417-20261120_N1928W15535_N1940W15535_N1940W15520_N1928W15520&flyToDatasetCenter=false&refPointLat=19.35890&refPointLon=-155.35300&colorscale=displacement&pixelSize=7&background=satellite&contours=true&minScale=-5&maxScale=5&profile=19.34980%2C-155.36334%2C19.35214%2C-155.20036) | [![](images/insarmaps/mintpy_vectors.jpg)](http://149.165.153.50/start/19.3424/-155.2826/11.9515?startDataset=S1_vert_087_124_mintpy_4-16_20260417-XXXXXXXX_N1897W15621_N1973W15621_N1973W15454_N1897W15454&flyToDatasetCenter=false&refPointLat=19.35890&refPointLon=-155.35300&colorscale=displacement&pixelSize=7&background=satellite&contours=true&minScale=-5&maxScale=5&profile=19.34980%2C-155.36334%2C19.35214%2C-155.20036) |

## Comparison

Velocities in the common period, 2026-04-25 to 2026-11-21, on a common 80 m grid. Standard deviation of the difference in cm/yr. Neither number depends on the reference point.

| | DISP-S1 and Sentinel-1 MintPy | NISAR and DISP-S1 | NISAR and Sentinel-1 MintPy |
|---|---|---|---|
| Vertical | correlation 0.89, std 1.3 | 0.21, 5.7 | 0.17, 4.3 |
| Horizontal | 0.88, 1.1 | 0.22, 2.9 | 0.36, 2.3 |
| Vertical, south of 19.36 N | 0.86, 1.3 | 0.01, 3.4 | 0.12, 3.4 |
| Horizontal, south of 19.36 N | 0.89, 1.0 | 0.36, 2.3 | 0.43, 2.1 |

## Profile comparison, April to October 2026

Both views show vectors along profile A–A′ (19.369 N, 155.388 W to 19.368 N, 155.222 W), with the same zoom and colour scale, ±9.7 cm/yr. The colour is the vertical velocity; the legend says LOS velocity, which is the label insarmaps gives all datasets. The arrows show the vertical and horizontal motion along the line, drawn on the topography, with a 10 cm/yr arrow for DISP-S1 and 20 cm/yr for NISAR. Each product uses its own period: DISP-S1 2026-04-17 to 2026-10-09 and NISAR 2026-04-20 to 2026-10-05, the dates common to its ascending and descending pair. The NISAR pair is the dolphin runs `HawaiiNisarA151` and `HawaiiNisarD72` with the ionosphere correction. Reference point 19.3589, -155.3530. Click to open in insarmaps.

| NISAR (dolphin, A151 and D72) | DISP-S1 (A124 and D87) |
|---|---|
| [![](images/insarmaps/nisar_desc_profile.jpg)](http://149.165.153.50/start/19.3430/-155.2982/11.7731?startDataset=NISAR_vert_072_151_dolphin_25-25_10-10_20260420-20261005_N1916W15607_N1981W15607_N1981W15478_N1916W15478&flyToDatasetCenter=false&pointLat=19.37437&pointLon=-155.38478&refPointLat=19.34690&refPointLon=-155.35437&colorscale=velocity&pixelSize=4.5&minScale=-9.694712609052658&maxScale=9.694712609052658&profile=19.36922%2C-155.38751%2C19.36767%2C-155.22194&startDate=20260420&endDate=20261005) | [![](images/insarmaps/disps1_desc_profile.jpg)](http://149.165.153.50/start/19.3430/-155.2982/11.7731?startDataset=S1_vert_087_124_disps1_20260417-20261009_N1928W15535_N1940W15535_N1940W15520_N1928W15520&flyToDatasetCenter=false&pointLat=19.37437&pointLon=-155.38478&refPointLat=19.34690&refPointLon=-155.35437&colorscale=velocity&pixelSize=4.5&minScale=-9.694712609052658&maxScale=9.694712609052658&profile=19.36922%2C-155.38751%2C19.36767%2C-155.22194&startDate=20260417&endDate=20261009) |

Commands for the DISP-S1 runs. They differ only in the flight direction and track:

```
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilaueaOct2026 --flight-dir asc --data-type disp-s1 --start-date 20260414 --end-date 20261018
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilaueaOct2026 --flight-dir desc --data-type disp-s1 --start-date 20260414 --end-date 20261018
```

Vertical and horizontal of the two pairs. The NISAR descending input is a one-time copy of `HawaiiNisarD72` resampled onto the grid of `HawaiiNisarA151`, because the two grids differ by about 0.03% in longitude and `horzvert_timeseries.py` requires them to match. The copy is in `HawaiiNisarD72_onA151grid/`:

```
horzvert_timeseries.bash HawaiiKilaueaOct2026DISPS1SenA124/S1_asc_124_dispS1_20260414-20261012_N1928W15535_N1940W15535_N1940W15520_N1928W15520.he5 HawaiiKilaueaOct2026DISPS1SenD87/S1_desc_087_dispS1_20260417-20261015_N1928W15535_N1940W15535_N1940W15520_N1928W15520.he5 --ref-lalo 19.3589 -155.3530 --submit
```

```
horzvert_timeseries.bash HawaiiNisarA151/dolphin/timeseries/NISAR_asc_151_dolphin_25-25_10-10_20251108-XXXXXXXX_N1926W15581_N1961W15581_N1961W15480_N1926W15480.he5 HawaiiNisarD72_onA151grid/NISAR_desc_072_dolphin_25-25_10-10_20251022-XXXXXXXX_N1916W15607_N1981W15607_N1981W15478_N1916W15478.he5 --ref-lalo 19.3589 -155.3530 --start-date 20260414 --end-date 20261018 --submit
```

## Commands

The runs differ in the satellite and data type, the flight direction, the end date, and the NISAR pair whose ionosphere is excluded or repaired.

```
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea --flight-dir desc --platform NISAR --start-date 20260414 --end-date 20261023 --stop upload_mintpy
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea --flight-dir asc --platform NISAR --start-date 20260414 --end-date 20261023 --stop upload_mintpy --mintpy.ionosphericDelay.excludeDate12 20261010_20261022 --sleep 900
minsarIsce3App.bash $TE/HawaiiKilaueaNisarA151.template --end-date 20261222 --stop upload_mintpy --mintpy.ionosphericDelay.excludeDate12 no --mintpy.ionosphericDelay.repairDate12 20261010_20261022 --sleep 900
minsarIsce3App.bash $TE/HawaiiKilaueaNisarD72.template --end-date 20261222 --stop upload_mintpy --mintpy.ionosphericDelay.repairDate12 20261017_20261029
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea2026 --flight-dir desc --data-type disp-s1 --start-date 20260414 --end-date 20261023 --sleep 1200
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea2026 --flight-dir asc --data-type disp-s1 --start-date 20260414 --end-date 20261023 --sleep 1200
minsarIsce3App.bash $TE/HawaiiKilauea2026DISPS1SenA124.template --end-date 20261222
minsarIsce3App.bash $TE/HawaiiKilauea2026DISPS1SenD87.template --end-date 20261222
minsarApp.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea2026 --flight-dir asc --start-date 20260414 --end-date 20261218 --mintpy
minsarApp.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea2026 --flight-dir desc --start-date 20260414 --end-date 20261218 --mintpy
```

The three `horzvert_timeseries.bash` runs differ in the input; the reference point is the same.

```
horzvert_timeseries.bash HawaiiKilaueaNisarA151 HawaiiKilaueaNisarD72 --mintpy --ref-lalo 19.304 -155.338 --submit
horzvert_timeseries.bash HawaiiKilauea2026DISPS1SenA124/S1_asc_124_dispS1_20260414-XXXXXXXX_N1928W15535_N1940W15535_N1940W15520_N1928W15520.he5 HawaiiKilauea2026DISPS1SenD87/S1_desc_087_dispS1_20260417-20261120_N1928W15535_N1940W15535_N1940W15520_N1928W15520.he5 --ref-lalo 19.304 -155.338 --submit
horzvert_timeseries.bash HawaiiKilauea2026SenA124 HawaiiKilauea2026SenD87 --mintpy --ref-lalo 19.304 -155.338 --force --submit
```

## Detailed conclusions

- **DISP-S1 and Sentinel-1 MintPy** show the same pattern. They use the same images, so errors they share, such as the atmosphere, do not show in this comparison. Their horizontal velocities differ by 0.6 cm/yr in the median.
- **Vectors along A–A′:** the two Sentinel-1 results agree: downward motion up to about 6 km from A, motion to the west and down at 6 to 9 km, and small motion to the east farther along. NISAR moves down along most of the line, most strongly at 11 to 14 km, where the Sentinel-1 results do not show it to this extent.
- **Subsidence south of the caldera:** 5.7 (DISP-S1) and 5.9 cm/yr (MintPy) at 19.372, -155.285. NISAR has 7.1 cm/yr there, but this is no agreement: relative to this reference point its whole area subsides, by 4.8 cm/yr in the median, against uplift of 0.4 to 0.6 cm/yr in the Sentinel-1 results.
- **Southeast:** both Sentinel-1 results have 3 cm/yr of horizontal motion to the east at 19.300, -155.215, NISAR 0.4 cm/yr.
- **NISAR southwest of the caldera:** a sharply bounded area drops by about 20 cm in September 2026, in both tracks. The Sentinel-1 results have only few pixels there and do not show it. It can be an unwrapping error or a change of the surface; this was not checked.
- **NISAR elsewhere:** south of 19.36 N, away from the caldera, the vertical velocities also have no correlation with Sentinel-1. The linear ramp removed only from NISAR can explain part of the broad differences, not the patches.
- **NISAR covers more:** it has data in the vegetated and caldera areas where Sentinel-1 has none, but no pixels were masked, so its unreliable areas are included.
- **NISAR ionosphere:** the GUNWs 2026-10-10 to 2026-10-22 (A151) and 2026-10-17 to 2026-10-29 (D72) mix two product versions, which makes their ionosphere screens wrong. They were repaired with a correction derived from Appalachia frames; an error in it would shift all later dates.
- **Last NISAR date:** A151 2026-12-21 has no ERA5 correction yet, which also affects vertical and horizontal on 2026-12-16.
- **Sign of horizontal:** positive is west in all three results (default `--horz-az-angle 90`).
- **Profile A–A′ with vectors:** both show a trough of arrows along the subsiding area, roughly 6 to 13 km for DISP-S1 and 7 to 15 km for NISAR. DISP-S1 has no data west of about 3.5 km; NISAR covers the whole line. The arrow scales differ, so compare directions rather than lengths.
- **Open:** the cause of the NISAR patches (unwrapping, ionosphere or surface change), and whether NISAR agrees better without the ramp removal or with a coherence mask.

The numbers are from `scripts/compare_kilauea.py`, relative to 19.359, -155.353.
