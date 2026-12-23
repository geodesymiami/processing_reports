# Kīlauea: NISAR, DISP-S1 and Sentinel-1 MintPy, April to December 2026

## Summary

Ascending, descending, vertical and horizontal time series of the area south of the Kīlauea summit (19.28 to 19.40 N, 155.355 to 155.200 W) from April to December 2026, made in three ways: NISAR GUNW with MintPy, OPERA DISP-S1, and Sentinel-1 with `minsarApp.bash` and MintPy.

## Conclusion

DISP-S1 and Sentinel-1 MintPy agree: vertical and horizontal velocities have a correlation of 0.9 and differ by 1.1 to 1.3 cm/yr. NISAR does not agree with either (correlation 0.2 to 0.4) and should not be interpreted yet. Both Sentinel-1 results show subsidence of about 5 cm/yr just south of the caldera.

## Data

| | NISAR | DISP-S1 | Sentinel-1 MintPy |
|---|---|---|---|
| Ascending | A151, 2026-04-25 to 2026-12-21, 20 dates | A124, 2026-04-14 to 2026-11-29, 40 dates | A124, 2026-04-14 to 2026-12-11, 47 dates |
| Descending | D72, 2026-04-20 to 2026-12-16, 18 dates | D87, 2026-04-17 to 2026-11-20, 35 dates | D87, 2026-04-17 to 2026-12-14, 42 dates |
| Vertical, horizontal | 2026-04-20 to 2026-12-16, 18 dates | 2026-04-17 to 2026-11-20, 35 dates | 2026-04-17 to 2026-12-08, 41 dates |
| Corrections in MintPy | ionosphere, ERA5, linear ramp, DEM error | none, OPERA product as delivered | ERA5, DEM error |
| Area with data | 100% | 87% | 78% |

NISAR looks to the left and Sentinel-1 to the right, so their line-of-sight maps are not expected to be the same. Vertical and horizontal can be compared directly.

## Velocity maps

Scale -10 to +10 cm/yr in all maps, reference point 19.304, -155.338 (marker). Each map covers the full period of its data. Click to open in insarmaps.

### Vertical, up positive

| NISAR | DISP-S1 | Sentinel-1 MintPy |
|---|---|---|
| [![](images/insarmaps/nisar_vert.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=NISAR_vert_072_151_mintpy_1-1_20260420-20261216_N1928W15536_N1940W15536_N1940W15520_N1928W15520&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/disps1_vert.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_vert_087_124_disps1_20260417-20261120_N1928W15535_N1940W15535_N1940W15520_N1928W15520&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/mintpy_vert.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_vert_087_124_mintpy_4-16_20260417-XXXXXXXX_N1897W15621_N1973W15621_N1973W15454_N1897W15454&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) |

### Horizontal, **west** positive

| NISAR | DISP-S1 | Sentinel-1 MintPy |
|---|---|---|
| [![](images/insarmaps/nisar_horz.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=NISAR_horz_072_151_mintpy_1-1_20260420-20261216_N1928W15536_N1940W15536_N1940W15520_N1928W15520&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/disps1_horz.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_horz_087_124_disps1_20260417-20261120_N1928W15535_N1940W15535_N1940W15520_N1928W15520&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/mintpy_horz.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_horz_087_124_mintpy_4-16_20260417-XXXXXXXX_N1897W15621_N1973W15621_N1973W15454_N1897W15454&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) |

### Ascending, line of sight, toward the satellite positive (NISAR A151, Sentinel-1 A124)

| NISAR | DISP-S1 | Sentinel-1 MintPy |
|---|---|---|
| [![](images/insarmaps/nisar_asc.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=NISAR_asc_151_mintpy_1-1_20260425-20261221&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/disps1_asc.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_asc_124_dispS1_20260414-XXXXXXXX_N1928W15535_N1940W15535_N1940W15520_N1928W15520&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/mintpy_asc.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_asc_124_mintpy_4-16_20260414-XXXXXXXX_N1946W15599_N1946W15508_N1896W15508_N1896W15599&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) |

### Descending, line of sight, toward the satellite positive (NISAR D72, Sentinel-1 D87)

| NISAR | DISP-S1 | Sentinel-1 MintPy |
|---|---|---|
| [![](images/insarmaps/nisar_desc.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=NISAR_desc_072_mintpy_1-1_20260420-20261216&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/disps1_desc.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_desc_087_dispS1_20260417-20261120_N1928W15535_N1940W15535_N1940W15520_N1928W15520&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) | [![](images/insarmaps/mintpy_desc.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_desc_087_mintpy_4-16_20260417-XXXXXXXX_N1973W15621_N1973W15454_N1897W15454_N1897W15621&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=19.304&refPointLon=-155.338) |

## Comparison

Velocities in the common period, 2026-04-25 to 2026-11-21, on a common 80 m grid. Standard deviation of the difference in cm/yr.

| | DISP-S1 and Sentinel-1 MintPy | NISAR and DISP-S1 | NISAR and Sentinel-1 MintPy |
|---|---|---|---|
| Vertical | correlation 0.89, std 1.3 | 0.21, 5.7 | 0.17, 4.3 |
| Horizontal | 0.88, 1.1 | 0.22, 2.9 | 0.36, 2.3 |
| Vertical, south of 19.36 N | 0.86, 1.3 | 0.01, 3.4 | 0.12, 3.4 |
| Horizontal, south of 19.36 N | 0.89, 1.0 | 0.36, 2.3 | 0.43, 2.1 |

![](images/timeseries.png)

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

- **DISP-S1 and Sentinel-1 MintPy** show the same pattern and nearly the same time series, date by date. They use the same images, so errors they share, such as the atmosphere, do not show in this comparison. Their horizontal velocities differ by 1.2 cm/yr on average.
- **Subsidence south of the caldera:** 5.4 (DISP-S1) and 5.8 cm/yr (MintPy) at 19.372, -155.285. NISAR has 1.8 cm/yr there.
- **Southeast:** both Sentinel-1 results have 6 cm/yr of horizontal motion to the east at 19.300, -155.215, NISAR 2 cm/yr.
- **NISAR southwest of the caldera:** a sharply bounded area drops by about 20 cm in September 2026, in both tracks. The Sentinel-1 results have only few pixels there and do not show it. It can be an unwrapping error or a change of the surface; this was not checked.
- **NISAR elsewhere:** south of 19.36 N, away from the caldera, the vertical velocities also have no correlation with Sentinel-1. The linear ramp removed only from NISAR can explain part of the broad differences, not the patches.
- **NISAR covers more:** it has data in the vegetated and caldera areas where Sentinel-1 has none, but no pixels were masked, so its unreliable areas are included.
- **NISAR ionosphere:** the GUNWs 2026-10-10 to 2026-10-22 (A151) and 2026-10-17 to 2026-10-29 (D72) mix two product versions, which makes their ionosphere screens wrong. They were repaired with a correction derived from Appalachia frames; an error in it would shift all later dates.
- **Last NISAR date:** A151 2026-12-21 has no ERA5 correction yet, which also affects vertical and horizontal on 2026-12-16.
- **Sign of horizontal:** positive is west in all three results (default `--horz-az-angle 90`).
- **Open:** the cause of the NISAR patches (unwrapping, ionosphere or surface change), and whether NISAR agrees better without the ramp removal or with a coherence mask.

The numbers and the time series figure are from `scripts/compare_kilauea.py`.
