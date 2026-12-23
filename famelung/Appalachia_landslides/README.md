# Appalachia landslides: Hot Springs and Pigeon River Gorge, NISAR at 5 m (vvfine)

## Summary

Two areas near Hot Springs (Tennessee–North Carolina border) were processed at 5 m pixels (`--resolution vvfine`) as `--stack` children of the whole-frame run of NISAR ascending track 47, frame 20, with the ionosphere correction of that frame. Two possible slides stand out, Del Rio (TN) and Jones Meadow (NC); elsewhere the velocities of ±10 cm/yr over 10 months follow slope direction rather than landslide shapes. The Pigeon River Gorge was processed the same way on ascending track 47 and descending track 127: the ascending run is usable where the frame covers it (61% of the area), the descending velocity is not usable because its ionosphere correction jumps in May 2026. MintPy runs on the NISAR GUNWs of 8 whole frames (tracks A47, A119, D127, D26) have 11 to 29 dates; only A47 frame 20 is clean, the others show frame-wide signals of 10 to 50 cm/yr, which the ionosphere correction of the GUNWs reduces in five frames but does not remove.

## Conclusion

Del Rio (about -10 cm/yr over a 350 m wide slope) and Jones Meadow (about +10 cm/yr next to -5 cm/yr within 150 m) are candidates, not confirmed slides. Across both areas the velocity changes sign between opposite valley sides (correlation with the east-west slope -0.32 and -0.35), and the two runs reproduce the same pattern where they overlap (correlation 0.68). Whether this is downslope creep or an artifact of the geometry or the DEM is open; the series has 24 dates in 10 months. The descending run of the Pigeon River Gorge, meant as the second track, has to be redone with the dates from 2026-05-30 on: the two GUNWs with 2026-05-18 are incoherent there, and so is the period across that date. The whole-frame MintPy runs, also with ionosphere correction, are too noisy for landslide velocities except A47 frame 20.

## Possible slides

Each image is the insarmaps view in which the site was picked, with a profile of velocity and topography. Color scale -10 to +10 cm/yr line-of-sight velocity, positive toward the satellite.

| Del Rio, TN (Hot Springs West) | Jones Meadow, NC (Hot Springs East) |
|---|---|
| [![](images/insarmaps/slide_delrio.jpg)](http://149.165.153.50/start/35.9189/-82.9800/15.4889?startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3589W08317_N3598W08317_N3598W08291_N3589W08291&flyToDatasetCenter=false&pointLat=35.93283&pointLon=-82.96168&colorscale=velocity&background=satellite&contours=true&minScale=-10&maxScale=10&profile=35.92043%2C-82.98905%2C35.92059%2C-82.97946) | [![](images/insarmaps/slide_jonesmeadow.jpg)](http://149.165.153.50/start/36.0236/-82.7002/16.6209?startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3588W08300_N3611W08300_N3611W08264_N3588W08264&flyToDatasetCenter=false&colorscale=velocity&pixelSize=10&background=satellite&contours=true&minScale=-10&maxScale=10&profile=36.02332%2C-82.70338%2C36.02466%2C-82.70022) |

- **Del Rio, TN** (35.920 N, 82.980 W, 400-550 m elevation, west of the French Broad River): an elongated area of -10 cm/yr and less, about 350 m wide along the 860 m profile, on a slope that rises to the east and so faces away from the satellite.
- **Jones Meadow, NC** (36.024 N, 82.702 W, about 1150 m elevation): a red area of about 150 m next to a blue one, on the slope below the 1250 m contour. Along the 320 m profile the velocity steps from about -5 to +8 cm/yr. A point at 36.02405 N, 82.70198 W moves 9 cm toward the satellite in 10 months (102 mm/yr, temporal coherence 0.64, phase similarity 0.88), mostly from 2026-05 on.

## Hot Springs West and East

Same color scale, satellite background and contours; each run keeps its own reference point. Made by `scripts/make_images.bash`.

| Hot Springs West, 2025-12-19 to 2026-10-15 (24 dates) | Hot Springs East, 2025-12-19 to 2026-10-15 (24 dates) |
|---|---|
| [![](images/insarmaps/hotsprings_west.jpg)](http://149.165.153.50/start/35.9350/-83.0381/12.0?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3589W08317_N3598W08317_N3598W08291_N3589W08291&colorscale=velocity&minScale=-10&maxScale=10&contours=true&background=satellite) | [![](images/insarmaps/hotsprings_east.jpg)](http://149.165.153.50/start/35.9950/-82.8154/11.4?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3588W08300_N3611W08300_N3611W08264_N3588W08264&colorscale=velocity&minScale=-10&maxScale=10&contours=true&background=satellite) |

## Pigeon River Gorge, ascending and descending

Same color scale, background and contours as the Hot Springs images; each run keeps its own reference point. Made by `scripts/make_images.bash`.

| A47 F20, 2025-12-19 to 2026-10-15 (24 dates) | D127 F70, 2025-10-26 to 2026-12-08 (29 dates), **not usable** |
|---|---|
| [![](images/insarmaps/pigeonriver_a47.jpg)](http://149.165.153.50/start/35.8870/-82.9045/11.4?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3579W08312_N3598W08312_N3598W08269_N3579W08269&colorscale=velocity&minScale=-10&maxScale=10&contours=true&background=satellite) | [![](images/insarmaps/pigeonriver_d127.jpg)](http://149.165.153.50/start/35.8870/-82.9045/11.4?flyToDatasetCenter=false&startDataset=NISAR_desc_127_dolphin_15-13-13-1-1_20251026-XXXXXXXX_N3579W08312_N3598W08312_N3598W08269_N3579W08269&colorscale=velocity&minScale=-10&maxScale=10&contours=true&background=satellite) |

- **A47:** no data in the south-east, where frame 20 ends. The narrow red line along that edge is an edge artifact.
- **D127:** the whole area is below -10 cm/yr (median -96 cm/yr). This is an error of the ionosphere correction, not motion: the median displacement is within 2 cm until 2026-04-24, then drops to -21 cm on 2026-05-18 and -75 cm on 2026-05-30 and stays there.

| D127, spread over the area (2nd to 98th percentile) | 2026-04-24 | 2026-05-18 | 2026-05-30 | 2026-12-08 |
|---|---|---|---|---|
| Ionosphere correction | 8 cm | 63 cm | 129 cm | 139 cm |
| Displacement before corrections | 13 cm | 35 cm | 25 cm | 19 cm |

## Frame used as stack

`AppalachiaF20NisarA47`, 100 m pixels, with the dates of the Hot Springs runs (`--start-date 20251214 --end-date 20261016`, 24 dates, 2025-12-19 to 2026-10-15). Of the 32 dates of the frame, 3 at the beginning (2025-11-01, 2025-11-25, 2025-12-07) and 5 at the end (2026-10-27, 2026-11-08, 2026-11-20, 2026-12-02, 2026-12-14) were removed because the ionospheric correction failed on them: with all 32 dates the frame shows bands of more than ±10 cm/yr. Same color scale; the reference point is moved from the northern edge of the frame (37.947 N, 83.374 W, 11 cm/yr below the median) to a central pixel at the median velocity (36.626 N, 84.344 W).

[![](images/insarmaps/frame_a47.jpg)](http://149.165.153.50/start/36.6204/-84.3444/7.0?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15_25-25_20-20_20251219-20261015_N3510W08623_N3814W08623_N3814W08246_N3510W08246&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=36.62583&refPointLon=-84.34382)

## Whole-frame MintPy runs (GUNW), 8 frames

MintPy on the NISAR GUNW interferograms of 2 frames each of ascending tracks 47 and 119 and descending tracks 127 and 26 (frames 20 and 70 north, 19 and 71 south), with ERA5 troposphere correction, ramp removal and DEM error correction, without ionosphere correction (`--stop mintpy`). Where the ASF has no GUNW connecting two parts of the series, the run uses the longest connected period (`missing_GUNW_pairs.txt`).

### Dates

Each cell is one track and frame, arranged as on a map. A missing connection is a period that no GUNW spans.

**Ascending**

| | A47 | A119 |
|---|---|---|
| **F20** | GSLC dates at ASF: 32 (20251101-20261214)<br>Dates in MintPy: **29**<br>Period used: 20251219-20261214<br>Missing connection: none (`--start-date 20251214`) | GSLC dates at ASF: 19 (20251106-20261219)<br>Dates in MintPy: **13**<br>Period used: 20260622-20261207<br>Missing connection: none (`--start-date 20260622`) |
| **F19** | GSLC dates at ASF: 16 (20251219-20261214)<br>Dates in MintPy: **15**<br>Period used: 20260617-20261214<br>Missing connection: none (`--start-date 20260617`) | GSLC dates at ASF: 19 (20251106-20261219)<br>Dates in MintPy: **13**<br>Period used: 20260622-20261207<br>Missing connection: none (`--start-date 20260617`) |

**Descending**

| | D127 | D26 |
|---|---|---|
| **F70** | GSLC dates at ASF: 30 (20251026-20261220)<br>Dates in MintPy: **29**<br>Period used: 20251026-20261208<br>Missing connection: none | GSLC dates at ASF: 14 (20251112-20261213)<br>Dates in MintPy: **11**<br>Period used: 20260628-20261213<br>Missing connection: 20251230-20260628 (180 days) |
| **F71** | GSLC dates at ASF: 19 (20251026-20261220)<br>Dates in MintPy: **13**<br>Period used: 20260623-20261208<br>Missing connection: 20260118-20260623 (156 days) | GSLC dates at ASF: 14 (20251112-20261213)<br>Dates in MintPy: **11**<br>Period used: 20260628-20261213<br>Missing connection: 20251230-20260628 (180 days) |

The last GSLC date of A119 (20261219) and D127 (20261220) has no GUNW yet.

### Velocity maps

Line-of-sight velocity, color scale -20 to +20 cm/yr for all runs. The images are arranged as on a map: north on top, west on the left. The reference is moved to a central pixel at the median velocity of each run, except for D127 F70, which keeps the MintPy reference (36.057 N, 83.890 W) because its centre is noisy. Made by `scripts/make_images_frames.bash`.

#### Ascending (A47, A119)

| | A47 | A119 |
|---|---|---|
| **F20** | [![](images/insarmaps/frame_AppalachiaF20NisarA47.jpg)](http://149.165.153.50/start/36.6129/-84.3413/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20251219-20261214&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.53651&refPointLon=-84.29662) | [![](images/insarmaps/frame_AppalachiaF20NisarA119.jpg)](http://149.165.153.50/start/36.6181/-82.2414/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_20260622-20261207&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.46458&refPointLon=-81.99188) |
| **F19** | [![](images/insarmaps/frame_AppalachiaF19NisarA47.jpg)](http://149.165.153.50/start/34.6413/-83.5867/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20260617-20261214&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.90381&refPointLon=-83.92525) | [![](images/insarmaps/frame_AppalachiaF19NisarA119.jpg)](http://149.165.153.50/start/34.6294/-81.4616/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_20260622-20261207_F19&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.73757&refPointLon=-81.34204) |

#### Descending (D127, D26)

| | D127 | D26 |
|---|---|---|
| **F70** | [![](images/insarmaps/frame_AppalachiaF70NisarD127.jpg)](http://149.165.153.50/start/36.6653/-83.6825/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20251026-20261208&colorscale=velocity&minScale=-20&maxScale=20&background=satellite) | [![](images/insarmaps/frame_AppalachiaF70NisarD26.jpg)](http://149.165.153.50/start/36.6574/-81.5339/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_20260628-20261213_F70&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.76989&refPointLon=-81.72181) |
| **F71** | [![](images/insarmaps/frame_AppalachiaF71NisarD127.jpg)](http://149.165.153.50/start/34.6999/-84.2985/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20260623-20261208&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.86940&refPointLon=-83.98768) | [![](images/insarmaps/frame_AppalachiaF71NisarD26.jpg)](http://149.165.153.50/start/34.6912/-82.3063/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_20260628-20261213_F71&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.94867&refPointLon=-82.19544) |

### Velocity range and quality

Velocity of each run relative to its central reference pixel, 2nd and 98th percentile (cm/yr): A47 F20 -5.4 to 4.1, A47 F19 -15.4 to 4.7, A119 F20 -13.1 to 17.1, A119 F19 -5.3 to 15.1, D127 F70 -54.3 to 7.7, D127 F71 -4.3 to 38.0, D26 F70 -13.7 to 40.0, D26 F71 -20.5 to 16.7.

- **A47 F20** (29 dates, 12 months) is the only run within about ±5 cm/yr over the whole frame.
- **A47 F19, A119 F20, D127 F71**: frame-wide patterns of 10 to 40 cm/yr (bands, ramps, patches tens of km across), too large and smooth for deformation; with 13-15 dates over 6 months, residual atmosphere or ionosphere maps directly into velocity.
- **D127 F70** (29 dates): below -20 cm/yr over most of the frame, with noisy points in the centre and south-west, also with the MintPy reference; the two pairs with 2026-05-18 are incoherent over most of the frame.

## Whole-frame MintPy runs with ionosphere correction

The same 8 frames, with the `ionospherePhaseScreen` layer of the GUNWs subtracted (`mintpy.ionosphericDelay.method = split_spectrum`); all other steps are as above. The runs above loaded this layer but did not apply it. The insarmaps datasets have `second_` before the dates.

- **Excluded screen, all frames:** the pair across late October 2026 (A47 20261015-20261027, A119 20261020-20261101, D127 20261021-20261102, D26 20261014-20261026). Subtracting its screen raises the scatter in every frame, e.g. from 1.0 to 2.9 rad in D127 F70. It is the first pair with product version P05036; no ionosphere is corrected across that step.
- **Start date, D127 F70:** 2026-05-30 (`mintpy.network.startDate`), which leaves 15 of 29 dates. The two pairs with 2026-05-18 have a coherence of 0.09 (frame median) and no valid connected component over most of the frame, so neither their phase nor their ionosphere screen is usable. The other frames keep their dates.

Same color scale as above, -20 to +20 cm/yr. The reference is moved to a central pixel at the median velocity of each run. Made by `scripts/make_images_frames_iono.bash`.

### Ascending with ionosphere correction (A47, A119)

| | A47 | A119 |
|---|---|---|
| **F20** | [![](images/insarmaps/frame_iono_AppalachiaF20NisarA47.jpg)](http://149.165.153.50/start/36.6129/-84.3413/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_second_20251219-20261214&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67315&refPointLon=-84.39888) | [![](images/insarmaps/frame_iono_AppalachiaF20NisarA119.jpg)](http://149.165.153.50/start/36.6181/-82.2414/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_second_20260622-20261207&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.57660&refPointLon=-82.18656) |
| **F19** | [![](images/insarmaps/frame_iono_AppalachiaF19NisarA47.jpg)](http://149.165.153.50/start/34.6413/-83.5867/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_second_20260617-20261214&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.72317&refPointLon=-83.43317) | [![](images/insarmaps/frame_iono_AppalachiaF19NisarA119.jpg)](http://149.165.153.50/start/34.6294/-81.4616/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_second_20260622-20261207_F19&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.57541&refPointLon=-81.30004) |

### Descending with ionosphere correction (D127, D26)

| | D127 | D26 |
|---|---|---|
| **F70** | [![](images/insarmaps/frame_iono_AppalachiaF70NisarD127.jpg)](http://149.165.153.50/start/36.6653/-83.6825/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_second_20260530-20261208&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67515&refPointLon=-83.53890) | [![](images/insarmaps/frame_iono_AppalachiaF70NisarD26.jpg)](http://149.165.153.50/start/36.6574/-81.5339/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_second_20260628-20261213_F70&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=37.00321&refPointLon=-81.33179) |
| **F71** | [![](images/insarmaps/frame_iono_AppalachiaF71NisarD127.jpg)](http://149.165.153.50/start/34.6999/-84.2985/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_second_20260623-20261208&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.89120&refPointLon=-84.71505) | [![](images/insarmaps/frame_iono_AppalachiaF71NisarD26.jpg)](http://149.165.153.50/start/34.6912/-82.3063/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_second_20260628-20261213_F71&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.85704&refPointLon=-81.85066) |

### Effect of the correction

LOS velocity in cm/yr over all valid pixels: standard deviation, and 2nd to 98th percentile relative to the median.

| Run | Dates | Std. without | Std. with | Range without | Range with |
|---|---|---|---|---|---|
| A47 F20 | 29 | 3.2 | 3.4 | -7.8 to 5.3 | -7.6 to 6.7 |
| A47 F19 | 15 | 6.0 | 7.3 | -11.6 to 13.7 | -13.5 to 17.6 |
| A119 F20 | 13 | 8.8 | 7.0 | -21.3 to 16.7 | -14.2 to 14.8 |
| A119 F19 | 13 | 5.9 | 4.8 | -7.2 to 17.2 | -9.1 to 10.0 |
| D127 F70 | 29 without, 15 with | 18.7 | 19.7 | -38.4 to 36.5 | -45.2 to 14.7 |
| D127 F71 | 13 | 12.5 | 9.6 | -33.0 to 19.8 | -20.3 to 20.8 |
| D26 F70 | 11 | 16.8 | 14.4 | -32.5 to 29.8 | -34.2 to 22.2 |
| D26 F71 | 11 | 10.9 | 8.4 | -22.1 to 20.3 | -21.9 to 14.4 |

- **Five frames improve** by 14 to 23% in standard deviation (A119, D26, D127 F71). Patterns of 10 to 20 cm/yr and more remain, larger than any expected deformation.
- **A47 F20** hardly changes and stays the cleanest frame; it is the only one with a full year of data.
- **A47 F19** has a larger velocity scatter although the correction works: the scatter of the single dates drops from about 4 to 2-3 cm. The step across the excluded October pair stays uncorrected and, with 7 weeks of data after it, maps into velocity (correlation 0.63). With a step solved for in October, the velocity scatter is 7.7 cm/yr without and 5.7 cm/yr with the correction.
- **D127 F70** is not a direct comparison, as the dates differ. The noisy points in the centre and south-west are gone with the May pairs; bands along the northern and southern edges remain.

## Whole-frame MintPy runs with the October screen repaired

The same runs, but the screen of the pair across late October 2026 is repaired (`mintpy.ionosphericDelay.repairDate12`) instead of left out: its error along slant range, common to all frames, is removed before the screen is subtracted (see [HotSpringsBig_NISAR](https://github.com/geodesymiami/processing_reports/blob/82fbfa8/famelung/HotSpringsBig_NISAR/README.md#ionospheric-correction)). All other steps and dates are the same. The insarmaps datasets end in `_repaired`. Same color scale, -20 to +20 cm/yr, and same reference pixels as above. Made by `scripts/make_images_frames_repaired.bash`.

### Ascending, repaired (A47, A119)

| | A47 | A119 |
|---|---|---|
| **F20** | [![](images/insarmaps/frame_repaired_AppalachiaF20NisarA47.jpg)](http://149.165.153.50/start/36.6129/-84.3413/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20251219-20261214_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67315&refPointLon=-84.39888) | [![](images/insarmaps/frame_repaired_AppalachiaF20NisarA119.jpg)](http://149.165.153.50/start/36.6181/-82.2414/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_20260622-20261207_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.57660&refPointLon=-82.18656) |
| **F19** | [![](images/insarmaps/frame_repaired_AppalachiaF19NisarA47.jpg)](http://149.165.153.50/start/34.6413/-83.5867/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20260617-20261214_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.72317&refPointLon=-83.43317) | [![](images/insarmaps/frame_repaired_AppalachiaF19NisarA119.jpg)](http://149.165.153.50/start/34.6294/-81.4616/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_20260622-20261207_repaired_F19&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.57541&refPointLon=-81.30004) |

### Descending, repaired (D127, D26)

| | D127 | D26 |
|---|---|---|
| **F70** | [![](images/insarmaps/frame_repaired_AppalachiaF70NisarD127.jpg)](http://149.165.153.50/start/36.6653/-83.6825/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20260530-20261208_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67515&refPointLon=-83.53890) | [![](images/insarmaps/frame_repaired_AppalachiaF70NisarD26.jpg)](http://149.165.153.50/start/36.6574/-81.5339/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_20260628-20261213_repaired_F70&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=37.00321&refPointLon=-81.33179) |
| **F71** | [![](images/insarmaps/frame_repaired_AppalachiaF71NisarD127.jpg)](http://149.165.153.50/start/34.6999/-84.2985/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20260623-20261208_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.89120&refPointLon=-84.71505) | [![](images/insarmaps/frame_repaired_AppalachiaF71NisarD26.jpg)](http://149.165.153.50/start/34.6912/-82.3063/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_20260628-20261213_repaired_F71&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.85704&refPointLon=-81.85066) |

### Repaired or left out

Standard deviation of the LOS velocity, and scatter of the displacement step across the October pair (half the 16th to 84th percentile range), over the pixels valid in all versions.

| Run | Velocity, left out (cm/yr) | Velocity, repaired (cm/yr) | October step, left out (cm) | October step, repaired (cm) |
|---|---|---|---|---|
| A47 F20 | 3.4 | 3.4 | 2.2 | 2.5 |
| A47 F19 | 7.4 | 6.2 | 2.1 | 1.3 |
| A119 F20 | 7.0 | 7.3 | 1.3 | 1.4 |
| A119 F19 | 4.9 | 4.6 | 1.8 | 1.3 |
| D127 F70 | 19.7 | 18.9 | 1.9 | 1.7 |
| D127 F71 | 9.6 | 8.9 | 1.9 | 1.5 |
| D26 F70 | 14.5 | 11.6 | 2.0 | 1.2 |
| D26 F71 | 8.4 | 9.5 | 2.0 | 1.6 |

- **The velocity improves in 5 frames,** most in D26 F70 (20%) and A47 F19 (16%), hardly changes in A47 F20 and gets worse in A119 F20 and D26 F71.
- **The October step** gets smaller in 6 frames and larger in A47 F20 and A119 F20, the two ascending frames of the Hot Springs area.
- **A47 F19** is back near the scatter without any ionosphere correction (6.0 cm/yr), while the scatter of the dates about the linear fit is 1.9 instead of 4.4 cm.

## Runs

| Area | AOI | Project | Pixels | Valid | Run time (wrapped, unwrap, timeseries, he5) |
|---|---|---|---|---|---|
| Hot Springs West | 35.89:35.98,-83.166:-82.91 | HotSpringsWestNisarA47 | 2191 x 4705 | 84% | 35 min, 6 min, 2 min, 3 min |
| Hot Springs East | 35.89:36.1,-82.99:-82.64 | HotSpringsEastNisarA47 | 4896 x 6487 | 73% | 1 h 42 min, 16 min, 7 min, 6 min |
| Pigeon River Gorge | 35.797:35.977,-83.114:-82.694 | PigeonRiverGorgeNisarA47 | 4291 x 7742 | 61% | 1 h 12 min, 12 min, 6 min, 8 min |
| Pigeon River Gorge | 35.797:35.977,-83.114:-82.694 | PigeonRiverGorgeNisarD127 | 4291 x 7742 | 90% | 1 h 35 min, 17 min, 7 min, 11 min |

The two Pigeon River Gorge runs ran at the same time on one 96-core, 1 TB node, with a peak memory of 224 GB each (phase linking).

- **Data:** NISAR GSLC frequency A, ascending track 47, frame 20, linked from the whole-frame project `AppalachiaF20NisarA47` (no own download); PigeonRiverGorgeNisarD127 uses descending track 127, frame 70, from `AppalachiaF70NisarD127`.
- **Dolphin:** half-window 6x6 (window 13x13), strides 1x1, ministack 15, 5 m pixels, OPERA troposphere correction, linear deramp.
- **Dates (Hot Springs):** 24 dates, 2025-12-19 to 2026-10-15 (`--start-date 20251214 --end-date 20261016`): of the 32 dates of the frame, 3 at the beginning and 5 at the end were removed because the ionospheric correction failed on them. Dolphin of the Hot Springs runs ran on all 32 dates; the HDF-EOS5 files keep the 24.
- **Ionosphere (Hot Springs):** GUNW correction of the whole frame with all 32 dates (`AppalachiaF20NisarA47/dolphin_coarse_ms15_all/iono_gunw`, 100 m pixels, reference 2025-11-01), warped onto the 5 m grid of each child. The Hot Springs time series have all 32 dates, which only this correction covers; the 24-date frame run's correction (`dolphin_coarse_ms15/iono_gunw`) would need the Hot Springs runs redone with the date window from `dolphin_wrapped`.
- **Dates and ionosphere (Pigeon River Gorge):** A47 has the same 24 dates, used from `dolphin_wrapped` on, with its own GUNW correction (`iono_gunw`, reference 2025-12-19). D127 has 29 dates and uses the correction of its parent (`AppalachiaF70NisarD127/dolphin_coarse/iono_gunw`, reference 2025-10-26).
- **Coverage:** the A47 images have no data south of a diagonal line, the southern edge of frame 20. With all 32 dates the frame run's valid area was only a strip of frame 20; the 24-date run covers the whole frame.

## Commands

The frame is run with all dates and then with the date window from `dolphin_wrapped`; the two areas differ in the AOI, and their second command redoes only the HDF-EOS5 step with the date window.

```
minsarIsce3App.bash AppalachiaF20 --flight-dir asc --platform NISAR --asf.relativeOrbit 47 --asf.frame 20 --whole-frame --resolution coarse
minsarIsce3App.bash AppalachiaF20 --flight-dir asc --platform NISAR --asf.relativeOrbit 47 --asf.frame 20 --whole-frame --resolution coarse --start-date 20251214 --end-date 20261016 --start dolphin_wrapped
minsarIsce3App.bash 35.89:35.98,-83.166:-82.91 HotSpringsWest --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine
minsarIsce3App.bash 35.89:35.98,-83.166:-82.91 HotSpringsWest --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine --start dolphin_2_he5 --start-date 20251214 --end-date 20261016
minsarIsce3App.bash 35.89:36.1,-82.99:-82.64 HotSpringsEast --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine --start dolphin_wrapped
minsarIsce3App.bash 35.89:36.1,-82.99:-82.64 HotSpringsEast --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine --start dolphin_2_he5 --start-date 20251214 --end-date 20261016
```

The two Pigeon River Gorge runs differ in the parent (track and frame) and the date window.

```
minsarIsce3App.bash 35.797:35.977,-83.114:-82.694 PigeonRiverGorge --stack AppalachiaF20NisarA47 --resolution vvfine --tropo-method opera --start-date 20251214 --end-date 20261016
minsarIsce3App.bash 35.797:35.977,-83.114:-82.694 PigeonRiverGorge --stack AppalachiaF70NisarD127 --resolution vvfine --tropo-method opera --start-date 20251001 --end-date 20261208
```

The 8 whole-frame runs differ in track, frame and start date; F20 A119 and F71 D127 were restarted from their templates.

```
minsarIsce3App.bash AppalachiaF20 --flight-dir asc --platform NISAR --asf.relativeOrbit 47 --asf.frame 20 --whole-frame --start-date 20251214 --end-date auto --stop mintpy
minsarIsce3App.bash AppalachiaF19 --flight-dir asc --platform NISAR --asf.relativeOrbit 47 --asf.frame 19 --whole-frame --start-date 20260617 --end-date auto --stop mintpy
minsarIsce3App.bash $SCRATCHDIR/TEMPLATES/AppalachiaF20NisarA119.template --whole-frame --start-date 20260622 --end-date 20261207 --stop mintpy
minsarIsce3App.bash AppalachiaF19 --flight-dir asc --platform NISAR --asf.relativeOrbit 119 --asf.frame 19 --whole-frame --start-date 20260617 --end-date auto --stop mintpy
minsarIsce3App.bash Appalachia --flight-dir desc --platform NISAR --asf.relativeOrbit 127 --asf.frame 70 --whole-frame --start-date 20251001 --end-date auto --stop mintpy
minsarIsce3App.bash Appalachia --flight-dir desc --platform NISAR --asf.relativeOrbit 127 --asf.frame 71 --whole-frame --start-date 20251001 --end-date auto --stop mintpy
minsarIsce3App.bash $SCRATCHDIR/TEMPLATES/AppalachiaF71NisarD127.template --dostep mintpy
minsarIsce3App.bash Appalachia --flight-dir desc --platform NISAR --asf.relativeOrbit 26 --asf.frame 70 --whole-frame --start-date 20251001 --end-date auto --stop mintpy
minsarIsce3App.bash Appalachia --flight-dir desc --platform NISAR --asf.relativeOrbit 26 --asf.frame 71 --whole-frame --start-date 20251001 --end-date auto --stop mintpy
```

The runs with ionosphere correction differ in template and dates; the correction, the excluded screen and the MintPy start date of D127 F70 are set in the templates.

```
minsarIsce3App.bash $TE/AppalachiaF20NisarA47.template --whole-frame --start-date 20251219 --end-date 20261214 --start mintpy --stop mintpy
minsarIsce3App.bash $TE/AppalachiaF19NisarA47.template --whole-frame --start-date 20260617 --end-date 20261214 --start mintpy --stop mintpy
minsarIsce3App.bash $TE/AppalachiaF20NisarA119.template --whole-frame --start-date 20260622 --end-date 20261207 --start mintpy --stop mintpy
minsarIsce3App.bash $TE/AppalachiaF19NisarA119.template --whole-frame --start-date 20260622 --end-date 20261207 --start mintpy --stop mintpy
minsarIsce3App.bash $TE/AppalachiaF70NisarD127.template --whole-frame --start-date 20260530 --end-date 20261208 --start mintpy --stop mintpy
minsarIsce3App.bash $TE/AppalachiaF71NisarD127.template --whole-frame --start-date 20260623 --end-date 20261208 --start mintpy --stop mintpy
minsarIsce3App.bash $TE/AppalachiaF70NisarD26.template --whole-frame --start-date 20260628 --end-date 20261213 --start mintpy --stop mintpy
minsarIsce3App.bash $TE/AppalachiaF71NisarD26.template --whole-frame --start-date 20260628 --end-date 20261213 --start mintpy --stop mintpy
```

## Velocity statistics

Linear fit of the displacement time series over all valid pixels, LOS velocity in cm/yr, and its correlation with the DEM height and slope.

| Run | 2nd percentile | Median | 98th percentile | Corr. with height | Corr. with east-west slope | Corr. with north-south slope |
|---|---|---|---|---|---|---|
| Hot Springs West | -9.9 | -1.7 | 4.0 | 0.06 | -0.32 | 0.02 |
| Hot Springs East | -9.7 | -1.7 | 4.6 | 0.08 | -0.35 | -0.01 |
| Pigeon River Gorge A47 | -12.1 | -3.1 | 3.4 | -0.04 | -0.28 | 0.00 |
| Pigeon River Gorge D127 (not usable) | -182.5 | -95.6 | -15.4 | -0.35 | -0.02 | -0.03 |
| Pigeon River Gorge D127, no ionosphere correction | -11.0 | 0.4 | 10.0 | | 0.06 | |

The Pigeon River Gorge rows use every 4th pixel in both directions. The last row is a test outside the workflow: the time series before correction, minus the OPERA troposphere, with a linear ramp removed from the velocity; it is not in insarmaps.

Pigeon River Gorge A47 against the Hot Springs runs in their overlap: correlation 0.80 with West (median difference -1.0, standard deviation of the difference 2.8 cm/yr) and 0.50 with East (-1.7 and 5.4 cm/yr).

Overlap of the two runs (35.89 to 35.98 N, 82.99 to 82.91 W, 155,000 sample points): correlation 0.68, median difference -2.0 cm/yr (different reference points), standard deviation of the difference 3.9 cm/yr against 5.3 (West) and 3.8 (East) cm/yr.

## Detailed conclusions

- **Possible slides:** both sites are on slopes and stand out from their surroundings, Jones Meadow by its sharp red-blue step, Del Rio by its size and uniform -10 cm/yr. Del Rio faces away from the satellite, like the slopes with the general negative bias, so it needs the same check against a DEM or geometry artifact; Jones Meadow's time series rises steadily from 2026-05 on, whereas a DEM error would follow each date's perpendicular baseline. Field or optical evidence is needed for either.
- **Frame:** with all 32 dates the frame velocity is dominated by bands of more than ±10 cm/yr; with the 24 dates it covers the whole frame with regional patterns within ±10 cm/yr (2nd to 98th percentile -6.5 to +8.0 cm/yr after moving the reference). The Hot Springs runs subtract the all-dates correction, which is the one with the bands, so part of their broad patterns may come from it.
- **Hot Springs West:** the map is a mosaic of blue and yellow-red patches a few hundred meters across that follow the valley sides along the French Broad River; the river itself and the flat valley floor are near zero. A few compact red spots sit on steep slopes (e.g. at the north-west corner), but they are no stronger than the slope pattern around them.
- **Hot Springs East:** the same slope pattern in the south (the Unaka Mountains), plus broader areas of -5 to -10 cm/yr in the north-east and centre that do not follow single slopes. These broad areas are larger than a landslide and look like residual atmosphere or ionosphere.
- **Comparison:** the two runs share the slope pattern in their overlap (correlation 0.68), so it is in the data and not noise of one phase linking. The velocity does not depend on height (correlation below 0.1), which rules out a height-dependent troposphere, but it depends on the east-west slope: slopes rising to the east have lower values. NISAR looks left, so on this ascending track it looks west from the east; these slopes face away from the satellite.
- **Pigeon River Gorge A47:** the same slope pattern as in the Hot Springs runs, with a wide area of -5 to below -10 cm/yr on both sides of the gorge in the centre. No single landslide was picked. Its ionosphere correction comes from the 24 good dates only, unlike that of the Hot Springs runs; the good agreement with Hot Springs West shows that the slope pattern there does not depend on that choice. The agreement with Hot Springs East is weaker, cause not checked.
- **Pigeon River Gorge D127:** the jump of May 2026 is in the ionosphere correction of the parent frame (`AppalachiaF70NisarD127`), so every `--stack` child of that frame has it. Without the correction the velocity is within about ±10 cm/yr and hardly depends on the east-west slope (0.06, against -0.28 in A47). Its correlation with A47 is 0.21. As ionosphere is then left in, this version is not good enough to decide between creep and artifact.
- **Whole frames, ionosphere correction:** the GUNW layer explains most of the scatter of the single interferograms (e.g. 4.8 to 1.1 rad in D127 F70, 2025-11-07 to 2025-12-13), but the velocity improves much less. Over 6 months a leftover of 5 cm is 10 cm/yr, and the uncorrected October step adds to it. A longer series should help more than another correction.
- **Open questions:**
  - Why D127 F70 loses coherence across 2026-05-18: the northern quarter of the frame stays coherent, and in the gorge 2026-04-24 to 2026-05-30 is incoherent too (0.07), so it is not only that date.
  - The October 2026 screens carry the same error along slant range in all 8 frames, at the change of the product version (P05023 to P05036), and can be repaired; see [HotSpringsBig_NISAR](https://github.com/geodesymiami/processing_reports/blob/82fbfa8/famelung/HotSpringsBig_NISAR/README.md#ionospheric-correction), which also lists all bad GUNWs. In the HotSpringsBig area the repair gives no better velocities than leaving the pair out; the whole frames are not tested.
  - Downslope creep or artifact? Downslope motion on a slope facing away from the satellite (west and down) is away from it, as seen, and on slopes facing it the horizontal part is toward it; but a DEM or geolocation error would also give opposite signs on opposite slopes. The HDF-EOS5 files carry no perpendicular baseline (0), so a DEM error cannot be fitted. A descending track with a working ionosphere correction (or a longer series) would separate the two.
  - The ionosphere correction comes from a 100 m frame run whose early dates jump by up to 0.7 m; the date window removes those dates from the files, but the correction is still referenced to 2025-11-01.
  - Why the all-dates frame run has only a strip of valid data.
