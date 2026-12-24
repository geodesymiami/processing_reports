# HotSpringsBig: NISAR ascending and descending at 15 m

## Summary

Which NISAR ascending and descending time series can be combined for horizontal and vertical deformation of the Hot Springs area (35.657 to 36.125 N, 83.296 to 82.510 W, 3660 km²), checked for 8 frames and processed with dolphin at 15 m on tracks A47 (frame 20) and A119 (frame 20), ascending, and D127 (frame 70), descending.

## Conclusion

A47 with D127 has the longest common coverage, 318 days in two periods, but only in the northern half. A119 with D127 covers 98% of the area for 168 days. The velocities are not yet reliable enough to combine.

## Data available

Full frames of the 4 tracks and the Hot Springs area (AOI):

![](images/map_frames.png)

GSLC images and GUNW pairs at the ASF, 2026-12-23.

![](images/availability.png)

## Data available with effective ionospheric correction

Periods linked by coherent GUNWs, whose ionosphere screens correct the time series.

![](images/availability_iono.png)

- **October 2026:** the screen of this pair is wrong in all frames (change of product version, P05023 to P05036). It is left out: the series continues, without correction for this one step.
- **Removed:** the incoherent pairs of A47 F20 (before 2025-12-19) and D127 F70 (2026-04-24 to 2026-05-30), and images without a GUNW.

## Combinations to be used for horizontal and vertical

Black box: Hot Springs area (AOI). Darker: covered by both tracks. Red: interstates, blue lines: rivers (© OpenStreetMap contributors). Velocity maps: line of sight, -10 to +10 cm/yr, positive toward the satellite; click to open in insarmaps.

### 1. A47 + D127: 318 days, northern half

![](images/overlap_1.png)

| A47<br>2025-12-19 to 2026-12-14 (360 days) | D127<br>2025-10-26 to 2026-04-24 (180 days) | D127<br>2026-05-30 to 2026-12-08 (192 days) |
|---|---|---|
| [![](images/insarmaps/hotspringsbig_a47.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15-13-13-3-3_20251219-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.98883&refPointLon=-82.98195) | [![](images/insarmaps/hotspringsbig_d127_winter.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_desc_127_dolphin_15-13-13-3-3_20251026-20260424_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.86717&refPointLon=-82.87430) | [![](images/insarmaps/hotspringsbig_d127.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_desc_127_dolphin_15-13-13-3-3_20260530-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.96612&refPointLon=-82.90354) |

### 2. A119 + D127: 168 days, whole area

![](images/overlap_2.png)

| A119<br>2026-06-22 to 2026-12-07 (168 days) | D127<br>2026-05-30 to 2026-12-08 (192 days) |
|---|---|
| [![](images/insarmaps/hotspringsbig_a119_square.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_asc_119_dolphin_15-13-13-3-3_20260622-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.78173&refPointLon=-82.93145) | [![](images/insarmaps/hotspringsbig_d127_square.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_desc_127_dolphin_15-13-13-3-3_20260530-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.96612&refPointLon=-82.90354) |

The 72 common days of last winter have only 5 ascending images and were not processed.

## Possible Landslides

D127, 2026-05-30 to 2026-12-08, line-of-sight velocity, -22.4 to +22.4 cm/yr. Profile A–A′ (35.993 N, 82.612 W, 300 m wide): east and vertical motion from A47 + D127, 2026-06-05 to 2026-12-02. Click to open in insarmaps.

[![](images/insarmaps/hotspringsbig_possible_landslide_1.jpg)](http://149.165.153.50/overlay/tg851601/HotSpringsBig/dolphin_vfine_ms15_A47_D127_20260530-20261208#/start/35.9914/-82.6085/15.6599?startDataset=NISAR_desc_127_dolphin_15-13-13-3-3_20260530-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&pointLat=36.00749&pointLon=-82.60574&refPointLat=36.07529&refPointLon=-82.72187&pixelSize=8.4&opacity=93&background=satellite&minScale=-22.36391454935074&maxScale=22.36391454935074&profile=35.99340%2C-82.61341%2C35.99292%2C-82.61002&profileWidth=300&startDate=20260623&endDate=20261208)

The slope at A–A′ moves east, downhill, at up to about 20 cm/yr along the profile. The two tracks do not agree well yet (see Detailed conclusions), so this is a candidate, not a confirmed landslide.

## Commands

The four runs differ in the parent track and frame, the dates and the October pair left out.

```
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBig --stack AppalachiaF20NisarA47 --resolution vfine --start-date 20251219 --end-date 20261214 --dolphin.ionosphericDelay.excludeDate12 20261015_20261027 --sleep 200
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBig --stack AppalachiaF20NisarA119 --resolution vfine --start-date 20260622 --end-date 20261207 --dolphin.ionosphericDelay.excludeDate12 20261020_20261101
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBig --stack AppalachiaF70NisarD127 --resolution vfine --start-date 20260530 --end-date 20261208 --dolphin.ionosphericDelay.excludeDate12 20261021_20261102
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBigWinter --stack AppalachiaF70NisarD127 --resolution vfine --start-date 20251026 --end-date 20260424 --iono-method gunw
```

## Detailed conclusions

- **The tracks do not agree yet.** A47 and A119 look from nearly the same direction, but over the same dates their velocities have a correlation of only 0.4 without smoothing. A47 and D127 have 0.02 in winter and 0.2 from June to December.
- **The motion is not steady:** the first and second half of each series give different velocities.
- **The two periods of D127 cannot be joined:** the images across May 2026 are incoherent. Combination 1 gives two results, not one series.
- **Open:** what causes the patterns from June to December 2026, and whether images of two winters are coherent, which could link the periods.
- **Details** of the ionosphere check, the bad GUNWs and the track comparison are in the [earlier, longer version](https://github.com/geodesymiami/processing_reports/blob/82fbfa8/famelung/HotSpringsBig_NISAR/README.md).
