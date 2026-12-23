# HotSpringsBig: NISAR on three tracks at 15 m (vfine), and the ionosphere correction of the 8 Appalachia frames

## Summary

The goal is vertical and horizontal deformation at 15 m (`--resolution vfine`), from ascending and descending time series that cover the same area, as large as possible, over the same period, as long as possible. The images and GUNWs of 8 frames were checked for this, and the Hot Springs area (35.657 to 36.125 N, 83.296 to 82.510 W, 3660 km²) was processed with dolphin on NISAR tracks A47, A119 and D127.

## Conclusion

The best combination is A47 F20 (ascending) with D127 F70 (descending): 39,000 km² in common and nearly 12 months, in two periods separated by a gap in May 2026. In the Hot Springs area A47 F20 covers the northern half; A119 F20 with D127 F70 covers 98%, but only from June 2026. Dolphin is the tool for it, as the GUNWs used by MintPy have 80 m pixels. The velocity maps are not yet reliable: over the same dates A47 and A119 agree only weakly (correlation 0.4), and the first and second half of each series give different velocities.

## Data available

Images (GSLC) and periods covered by GUNWs at the ASF, 2026-12-23. Made by `scripts/availability.py`.

![](images/availability.png)

| Frame | Images | First and last image | GUNW pairs | Periods linked by usable GUNWs |
|---|---|---|---|---|
| A47 F20 | 32 | 20251101, 20261214 | 31 | **20251219-20261214 (29 dates)** |
| A47 F19 | 16 | 20251219, 20261214 | 14 | 20260617-20261214 (15) |
| A119 F20 | 19 | 20251106, 20261219 | 16 | 20251106-20260117 (5), 20260622-20261207 (13) |
| A119 F19 | 19 | 20251106, 20261219 | 16 | 20251106-20260117 (5), 20260622-20261207 (13) |
| D127 F70 | 30 | 20251026, 20261220 | 29 | **20251026-20260424 (13), 20260530-20261208 (15)** |
| D127 F71 | 19 | 20251026, 20261220 | 16 | 20251026-20260118 (5), 20260623-20261208 (13) |
| D26 F70 | 14 | 20251112, 20261213 | 12 | 20251112-20251230 (3), 20260628-20261213 (11) |
| D26 F71 | 14 | 20251112, 20261213 | 12 | 20251112-20251230 (3), 20260628-20261213 (11) |

D127 F70 has two duplicate GUNWs among the 29. The pair across late October 2026 has a poor ionosphere screen in every frame and is repaired or left out (see [Ionospheric correction](#ionospheric-correction)).

### Combinations used for vertical and horizontal

Each combination needs an ascending and a descending series over the same area and period. Colored: the part of the Hot Springs area (black box) covered by both.

![](images/map_combinations.png)

| | Ascending | Descending | Area | Common period | Images (ascending / descending) |
|---|---|---|---|---|---|
| **1. Winter** | A47 F20 | D127 F70 | north, 49% | 2025-12-19 to 2026-04-24, 4 months | 10 / 10 |
| **2. Summer to autumn, whole area** | A119 F20 | D127 F70 | 98% | 2026-06-22 to 2026-12-08, 5.5 months | 13 / 13 |
| **3. Summer to autumn, north** | A47 F20 | D127 F70 | north, 49% | 2026-05-30 to 2026-12-08, 6 months | 15 / 15 |

- **North:** 1 and 3 together cover nearly 12 months, except for the 5 weeks from 2026-04-24 to 2026-05-30, which D127 cannot bridge. They are two results, not one series.
- **South and east:** only 2. The 5 winter images of A119 span 10 weeks and are not used.
- **2 and 3** check each other in the north: the same descending data, independent ascending data.
- **Before combining:** the velocities of A47 and A119, which look from nearly the same direction, agree only in part, see [below](#a47-and-a119-over-the-same-dates).

| Dolphin run | Used in | State (2026-12-23) |
|---|---|---|
| HotSpringsBigNisarA47, one series 2025-12-19 to 2026-12-14 | 1, 3 | done |
| HotSpringsBigNisarA119 | 2 | done |
| HotSpringsBigNisarD127 | 2, 3 | done |
| HotSpringsBigWinterNisarD127, 2025-10-26 to 2026-04-24 | 1 | done |

### All possible combinations

Frame boundaries, and the ascending/descending combination that covers each part in the two periods. Where several cover it, the one with the longest common period is shown. Made by `scripts/coverage_map.py`.

![](images/map_frames.png)

The Hot Springs area (black box):

![](images/map_hotsprings.png)

| Hot Springs area | Winter 2025/26 | June to December 2026 |
|---|---|---|
| North (49%) | **A47 F20 + D127 F70**, 2025-12-19 to 2026-04-24 | **A47 F20 + D127 F70**, 2026-05-30 to 2026-12-08 |
| South and east (49%) | A119 F20 + D127 F70, 2025-11-06 to 2026-01-17 (5 ascending dates) | **A119 F20 + D127 F70**, 2026-06-22 to 2026-12-07 |
| Eastern edge (2%) | A119 F20 + D26, 2025-11-12 to 2025-12-30 (3 descending dates) | A119 F20 + D26, 2026-06-28 to 2026-12-07 |

In the south, A47 F19 could replace A119 F20 from 2026-06-17, without a longer period.

All combinations by frame:

| Ascending | Descending | Common area | Share of the Hot Springs area | Common periods |
|---|---|---|---|---|
| **A47 F20** | **D127 F70** | 39,200 km² | 49% (north) | 20251219-20260424 and 20260530-20261208 |
| **A119 F20** | **D127 F70** | 25,600 km² | 98% | 20251106-20260117 and 20260622-20261207 |
| A119 F20 | D26 F70 | 39,600 km² | 44% | 20251112-20251230 and 20260628-20261207 |
| A47 F19 | D127 F71 | 36,500 km² | 0% | 20260623-20261208 |
| A119 F19 | D26 F71 | 37,000 km² | 0% | 20251112-20251230 and 20260628-20261207 |
| A47 F19 | D127 F70 | 4,000 km² | 42% (south) | 20260617-20261208 |

- **D127 F70 cannot be joined across May 2026.** In the Hot Springs area the image of 2026-05-18 is incoherent with all others (0.05, the noise level), and 2026-04-24 to 2026-05-30 has 0.07. The two periods have to be processed separately, each with its own velocity.
- **Images of two winters may close the gaps:** 2025-12-13 to 2026-12-08 has a coherence of 0.22 on D127 F70, the highest of all pairs across May 2026.
- **A47 F19 is not needed** for the Hot Springs area: it covers the southern 43%, in a period in which A119 F20 covers all of it.

### Dolphin or MintPy

| | Dolphin (GSLC) | MintPy (GUNW) |
|---|---|---|
| Pixel | 15 m (`vfine`) | 80 m, here 160 m (2 x 2 looks) |
| Area per run | limited by memory: 81 GB for the 3660 km² and 29 dates | whole frame, about 56,000 km² |
| Run time | 45 to 60 min for the Hot Springs area | about 10 min per frame |
| Ionosphere | GUNW screens, October pair repaired or left out | the same screens, the same options |

**Dolphin** gives the result; MintPy cannot, because of its pixel size. MintPy is useful to check the ionosphere correction of a whole frame before the long dolphin runs, as both use the same screens.

## Next steps

1. **Vertical and horizontal** are on hold until the tracks [agree better](#a47-and-a119-over-the-same-dates) over the same dates. They follow for the [three combinations](#combinations-used-for-vertical-and-horizontal).
2. **Larger area:** extend to the 39,200 km² that A47 F20 and D127 F70 share, about 11 times the present area. By memory this needs 3 to 4 tiles on a 1 TB node.
3. **Join the periods:** repeat the coherence test in January and February 2027 (`scripts/winter_gap_coherence.py`). If two winters are coherent, both periods of D127 F70 and the winter dates of A119 F20 can be linked.
4. **Frame edges:** mask the stripes and the rim along the eastern edge of D127 before combining it with an ascending track.

## Velocity maps

Line-of-sight velocity, -10 to +10 cm/yr, positive toward the satellite. The reference is moved to a central pixel at the median velocity of each run. Made by `scripts/make_images.bash`.

| A47 F20, 2025-12-19 to 2026-12-14 (29 dates) | A119 F20, 2026-06-22 to 2026-12-07 (13 dates) | D127 F70, 2026-05-30 to 2026-12-08 (15 dates) |
|---|---|---|
| [![](images/insarmaps/hotspringsbig_a47.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15-13-13-3-3_20251219-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.98883&refPointLon=-82.98195) | [![](images/insarmaps/hotspringsbig_a119.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_asc_119_dolphin_15-13-13-3-3_20260622-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.78173&refPointLon=-82.93145) | [![](images/insarmaps/hotspringsbig_d127.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_desc_127_dolphin_15-13-13-3-3_20260530-XXXXXXXX_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.96612&refPointLon=-82.90354) |

In the maps and statistics the October pair is left out:

| Run | Valid | 2nd to 98th percentile about the median (cm/yr) | Std. (cm/yr) |
|---|---|---|---|
| A47 | 49% | -5.6 to 4.8 | 4.3 |
| A119 | 90% | -9.4 to 11.4 | 5.0 |
| D127 | 89% | -9.0 to 10.1 | 5.3 |

Linear fit on every 4th pixel. Correlation of the velocities between tracks: A47 with A119 -0.11, A47 with D127 0.01, A119 with D127 0.08.

### D127 F70 in winter

The first period of D127, 2025-10-26 to 2026-04-24 (13 dates), for combination 1. Same color scale; all ionosphere screens of this period are good.

[![](images/insarmaps/hotspringsbig_d127_winter.jpg)](http://149.165.153.50/start/35.8910/-82.9053/10.0?flyToDatasetCenter=false&startDataset=NISAR_desc_127_dolphin_15-13-13-3-3_20251026-20260424_N3564W08331_N3614W08331_N3614W08250_N3564W08250&colorscale=velocity&minScale=-10&maxScale=10&background=satellite&refPointLat=35.86717&refPointLon=-82.87430)

- **Statistics:** 90% valid, 2nd to 98th percentile -8.6 to 9.5 cm/yr, standard deviation 4.3 cm/yr without the 0.2% of the pixels that are more than 30 cm/yr from the median. The steps between dates scatter by 0.6 to 1.9 cm.
- **No agreement with A47 over the same winter** (10 dates each, 2025-12-19 to 2026-04-24, north): the correlation of the velocities is 0.02, and 0.03 to 0.05 with smoothing over 0.5 to 5 km. With 5 km the standard deviation is 2.0 (A47) and 3.7 cm/yr (D127). The tracks look from opposite sides, so horizontal motion would lower the correlation, but motion that is mostly vertical would raise it.
- **Halves of the period:** correlation 0.13 for D127 and 0.21 for A47 (0.5 km), so the winter patterns are mostly not steady either.

### October screen repaired or left out

Both versions were made from the same time series.

| Run | Step across October, left out (cm) | Repaired (cm) | Other steps (cm) | Velocity scatter, left out (cm/yr) | Repaired (cm/yr) |
|---|---|---|---|---|---|
| A47 | 0.6 | 1.2 | 0.6 to 2.1 | 2.2 | 2.2 |
| A119 | 0.9 | 1.4 | 0.8 to 1.8 | 4.5 | 5.2 |
| D127 | 1.5 | 1.7 | 0.9 to 2.4 | 4.6 | 5.1 |

Scatter is half the 16th to 84th percentile range. With the repair the October step is in the range of the other steps, but larger than without any correction. In an area of 50 x 70 km the ionosphere change of this pair is probably small, so that what the repair leaves over is about as large.

For the whole frames, the repair improves the velocity in 5 of 8, but not in A47 F20 (3.4 cm/yr both ways) and A119 F20 (7.0 to 7.3 cm/yr); D127 F70 improves slightly (19.7 to 18.9 cm/yr). See [Appalachia_landslides](../Appalachia_landslides/README.md#whole-frame-mintpy-runs-with-the-october-screen-repaired).

### A47 and A119 over the same dates

Velocities of the three runs from late June to December 2026 (A47 14 dates, A119 and D127 13), on the pixels valid in all, which lie in the north. Made by `scripts/compare_tracks.py`.

| Smoothing | A47 std. (cm/yr) | A119 std. | D127 std. | A47 minus A119 std. | Corr. A47, A119 | Corr. A47, D127 | Corr. A119, D127 |
|---|---|---|---|---|---|---|---|
| none | 6.8 | 4.9 | 5.7 | 6.6 | 0.38 | 0.20 | 0.14 |
| 0.5 km | 5.2 | 3.5 | 4.5 | 5.2 | 0.32 | 0.37 | 0.26 |
| 5 km | 4.2 | 2.8 | 3.7 | 4.5 | 0.21 | 0.49 | 0.37 |

The October pair is left out in all three. With 0.5 km smoothing, by the handling of the pair:

| October pair | A47 std. (cm/yr) | A119 std. | D127 std. | Corr. A47, A119 | Corr. A47, D127 | Corr. A119, D127 |
|---|---|---|---|---|---|---|
| repaired in all three | 6.6 | 4.1 | 5.2 | 0.52 | 0.54 | 0.53 |
| left out in A47 and A119, repaired in D127 | 5.2 | 3.5 | 5.2 | 0.32 | 0.39 | 0.27 |
| left out in all three | 5.2 | 3.5 | 4.5 | 0.32 | 0.37 | 0.26 |

- **Leaving the pair out is better in this area for all three tracks:** the velocity standard deviation is 14 to 21% lower.
- **The tracks agree only weakly.** Part of the pattern they shared came from the repaired screens of A47 and A119. The repaired screen of D127 added scatter, but hardly any agreement.
- **A47 and D127** keep a correlation of 0.5 over 5 km and more, although they look from opposite sides.
- **It is not steady motion.** The velocities of the first and second half of the period have a correlation of 0.17 (A47), -0.29 (A119) and 0.03 (D127) without smoothing.
- **Terrain height** does not explain what is left: removing a linear dependence on it does not lower the correlation between the tracks.
- **The difference** between A47 and A119 is about as large as the velocities, so vertical and horizontal would mostly show errors.

## Ionospheric correction

Each GUNW has an ionosphere screen (`ionospherePhaseScreen`), which is subtracted from the time series. The GUNWs form a chain of consecutive dates, so one bad screen shifts all later dates.

### Which GUNWs are bad

Checked: the 127 pairs in the 8 project directories and 19 of the 21 further pairs at the ASF (state 2026-12-23); the other two are duplicate versions of D127 F70 pairs that are in use. For each pair, the scatter of the unwrapped phase was compared without and with the screen subtracted, after removing a plane (as the processing does). Values of the 127 pairs: [data/gunw_pairs_8frames.csv](data/gunw_pairs_8frames.csv), made by `scripts/gunw_iono_check.py`. The 16 early pairs of A119, D127 F71 and D26, not used in the runs, are good (0.4 to 1.4 rad with the screen). For good pairs the scatter with the screen is typically 0.9 rad (1 rad is 1.9 cm).

| Frame | Bad pair | What is wrong | Handling |
|---|---|---|---|
| A47 F20 | **20261015_20261027** | screen: 1.5 rad without, 2.8 with | excluded |
| A47 F19 | **20261015_20261027** | screen: 2.4 rad without, 3.4 with | excluded |
| A119 F20 | **20261020_20261101** | screen: 0.7 rad without, 3.0 with | excluded |
| A119 F19 | **20261020_20261101** | screen: 1.0 rad without, 3.0 with | excluded |
| D127 F70 | **20261021_20261102** | screen: 1.1 rad without, 3.3 with | excluded |
| D127 F71 | **20261021_20261102** | screen: 1.2 rad without, 2.9 with | excluded |
| D26 F70 | **20261014_20261026** | screen: 0.9 rad without, 2.9 with | excluded |
| D26 F71 | **20261014_20261026** | screen: 1.0 rad without, 2.9 with | excluded |
| D127 F70 | **20260424_20260518**, **20260518_20260530** | incoherent (0.09) except the northern quarter; interferogram and screen unusable | start 2026-05-30 |
| A47 F20 | **20251101_20251125**, **20251125_20251207**, **20251207_20251219** | incoherent (0.07 to 0.08); interferogram and screen unusable | start 2025-12-19 |

To watch, but used:

- **D127 F70, 20260530_20260611:** the screen removes half of the total signal (11.5 to 6.0 rad), but with a plane removed the scatter rises from 1.8 to 2.4 rad. It is the first pair of the D127 series.
- **D127 F71, 20260717_20260822 and 20260822_20260903:** the screen halves the scatter, but 3.3 and 4.0 rad remain, the largest values of all used pairs.

### Settings

Two keys handle the October pair, both keep all dates. They exist for MintPy (`mintpy.ionosphericDelay.`) and dolphin (`dolphin.ionosphericDelay.`):

- `excludeDate12` leaves the screen out: no ionosphere change is applied across that step.
- `repairDate12` uses the screen with its error removed. It accepts only pairs from P05023 to P05036 images.

| Frame | October pair | Whole-frame MintPy, last run | Dolphin, Hot Springs area |
|---|---|---|---|
| A47 F20 | 20261015_20261027 | repaired | HotSpringsBigNisarA47: left out |
| A47 F19 | 20261015_20261027 | repaired |  |
| A119 F20 | 20261020_20261101 | repaired | HotSpringsBigNisarA119: left out |
| A119 F19 | 20261020_20261101 | repaired |  |
| D127 F70 | 20261021_20261102 | repaired | HotSpringsBigNisarD127: left out |
| D127 F71 | 20261021_20261102 | repaired |  |
| D26 F70 | 20261014_20261026 | repaired |  |
| D26 F71 | 20261014_20261026 | repaired |  |

D127 F70 also needs `mintpy.network.startDate = 20260530`. MintPy versions with the pair left out are kept on insarmaps too. A dolphin run with `--stack` does not take the setting over from the `Appalachia*` template; it needs the dolphin key in its own command or template.

### Why the October screens fail

![](images/october_screens.png)

Unwrapped phase, ionosphere screen and their difference for the October pair of all 8 frames. The difference shows the same stripes along the flight direction everywhere, strongest at near range.

- It is the only pair in each frame that joins images of two product versions, P05023 and P05036. Pairs within P05036 are fine.
- The error is in the images, not in the GUNW processing: a split-spectrum estimate made directly from the A47 F20 images fails at the same step (1.4 cm without, 5.8 cm with).
- As a function of slant range the error is the same curve in all frames and tracks:

![](images/october_range_profile.png)

**The October screens can be repaired.** The curve was estimated from the other 7 frames and removed from the screen of the 8th. The scatter then falls to the level of good pairs, and in 6 of 8 frames below that without correction (rad, plane removed, `scripts/october_range_profile.py`):

| Frame | No correction (pair left out) | Screen as delivered | Screen repaired |
|---|---|---|---|
| A47 F20 | 1.5 | 2.8 | 1.1 |
| A47 F19 | 2.4 | 3.4 | 1.9 |
| A119 F20 | 0.7 | 3.0 | 0.8 |
| A119 F19 | 1.0 | 3.0 | 0.8 |
| D127 F70 | 1.1 | 3.3 | 1.0 |
| D127 F71 | 1.2 | 2.9 | 1.1 |
| D26 F70 | 0.9 | 2.9 | 0.8 |
| D26 F71 | 1.0 | 2.9 | 1.1 |

### Longest possible time series

Longest period with an ionosphere correction from GUNWs. A gap is a period that no GUNW at the ASF spans.

| Frame | Dates used | Period used | Dates left out | Can it be longer? |
|---|---|---|---|---|
| A47 F20 | 29 of 32 | 20251219-20261214 | 3 before 2025-12-19, incoherent | no |
| A47 F19 | 15 of 16 | 20260617-20261214 | 20251219, gap of 180 days | only by one isolated date |
| A119 F20 | 13 of 19 | 20260622-20261207 | 5 dates 20251106-20260117, gap of 156 days; 20261219, no GUNW yet | no: incoherent across the gap (see below) |
| A119 F19 | 13 of 19 | 20260622-20261207 | as A119 F20 | probably not: the same 156 to 180 days, not measured |
| D127 F70 | 15 of 30 | 20260530-20261208 | 14 dates 20251026-20260518, separated by incoherent pairs; 20261220, no GUNW yet | not as one series; 20251026-20260424 (13 dates) is good as a separate one |
| D127 F71 | 13 of 19 | 20260623-20261208 | 5 dates 20251026-20260118, gap of 156 days; 20261220, no GUNW yet | probably not: the same 156 to 180 days, not measured |
| D26 F70 | 11 of 14 | 20260628-20261213 | 3 dates 20251112-20251230, gap of 180 days | probably not: the same 156 to 180 days, not measured |
| D26 F71 | 11 of 14 | 20260628-20261213 | as D26 F70 | probably not: the same 156 to 180 days, not measured |

The screens of the pairs before the gaps are good; only the link across the gap is missing.

**Coherence across the winter gap, A119 F20.** All 65 combinations of the 5 winter images with the 13 later ones were measured on 60 patches of 5 x 5 km over the frame (100 m window, median of the patches; `scripts/winter_gap_coherence.py`). The noise level of the estimate is 0.04.

| Pair | Coherence | Area with coherence above 0.3 |
|---|---|---|
| 20260622_20260704, normal 12-day pair | 0.49 | 84% |
| 20260117_20260622, across the gap | 0.08 | 2.5% |
| 20260105_20261101, best of the 65 | 0.13 | 6% |

The best links are from winter to late October and November, when the leaves are off, in spite of the longer time. The coherent area is scattered and too small to unwrap.

**Velocity maps of these periods.** Whole-frame MintPy runs from [Appalachia_landslides](../Appalachia_landslides/README.md#whole-frame-mintpy-runs-with-the-october-screen-repaired), with the ionosphere correction and the October screen repaired. Line-of-sight velocity, -20 to +20 cm/yr, positive toward the satellite; the reference is a central pixel at the median velocity of each run. North on top, west on the left.

| Ascending, A47 | Ascending, A119 |
|---|---|
| **A47 F20**, 2025-12-19 to 2026-12-14 (29 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF20NisarA47.jpg)](http://149.165.153.50/start/36.6129/-84.3413/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20251219-20261214_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67315&refPointLon=-84.39888) | **A119 F20**, 2026-06-22 to 2026-12-07 (13 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF20NisarA119.jpg)](http://149.165.153.50/start/36.6181/-82.2414/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_20260622-20261207_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.57660&refPointLon=-82.18656) |
| **A47 F19**, 2026-06-17 to 2026-12-14 (15 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF19NisarA47.jpg)](http://149.165.153.50/start/34.6413/-83.5867/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20260617-20261214_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.72317&refPointLon=-83.43317) | **A119 F19**, 2026-06-22 to 2026-12-07 (13 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF19NisarA119.jpg)](http://149.165.153.50/start/34.6294/-81.4616/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_20260622-20261207_repaired_F19&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.57541&refPointLon=-81.30004) |

| Descending, D127 | Descending, D26 |
|---|---|
| **D127 F70**, 2026-05-30 to 2026-12-08 (15 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF70NisarD127.jpg)](http://149.165.153.50/start/36.6653/-83.6825/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20260530-20261208_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67515&refPointLon=-83.53890) | **D26 F70**, 2026-06-28 to 2026-12-13 (11 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF70NisarD26.jpg)](http://149.165.153.50/start/36.6574/-81.5339/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_20260628-20261213_repaired_F70&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=37.00321&refPointLon=-81.33179) |
| **D127 F71**, 2026-06-23 to 2026-12-08 (13 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF71NisarD127.jpg)](http://149.165.153.50/start/34.6999/-84.2985/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20260623-20261208_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.89120&refPointLon=-84.71505) | **D26 F71**, 2026-06-28 to 2026-12-13 (11 dates)<br>[![](../Appalachia_landslides/images/insarmaps/frame_repaired_AppalachiaF71NisarD26.jpg)](http://149.165.153.50/start/34.6912/-82.3063/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_20260628-20261213_repaired_F71&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.85704&refPointLon=-81.85066) |

Only A47 F20, with a full year, is nearly free of frame-wide patterns. The others cover 5.5 to 6.5 months and have patterns of 10 to 20 cm/yr and more, too large and smooth for deformation.

### Three largest overlap areas

The ascending/descending frame pairs with the largest common area times longest common period. Map: common area in purple, Hot Springs area as black box. Bars: periods linked by usable GUNWs, with the common periods shaded. The velocity maps show the longest period of each frame, with the same color scale (-20 to +20 cm/yr) and references as above. Made by `scripts/overlap_areas.py` and `scripts/make_images_overlap.bash`.

| Overlap in space and time | Ascending | Descending |
|---|---|---|
| ![](images/overlap_1.png) | **A47 F20**, 2025-12-19 to 2026-12-14 (29 dates)<br>[![](images/insarmaps/overlap_F20NisarA47.jpg)](http://149.165.153.50/start/36.6129/-84.3413/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20251219-20261214_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67315&refPointLon=-84.39888) | **D127 F70**, 2026-05-30 to 2026-12-08 (15 dates)<br>[![](images/insarmaps/overlap_F70NisarD127.jpg)](http://149.165.153.50/start/36.6653/-83.6825/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20260530-20261208_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.67515&refPointLon=-83.53890) |
| ![](images/overlap_2.png) | **A119 F20**, 2026-06-22 to 2026-12-07 (13 dates)<br>[![](images/insarmaps/overlap_F20NisarA119.jpg)](http://149.165.153.50/start/36.6181/-82.2414/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_119_mintpy_2-2_20260622-20261207_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=36.57660&refPointLon=-82.18656) | **D26 F70**, 2026-06-28 to 2026-12-13 (11 dates)<br>[![](images/insarmaps/overlap_F70NisarD26.jpg)](http://149.165.153.50/start/36.6574/-81.5339/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_026_mintpy_2-2_20260628-20261213_repaired_F70&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=37.00321&refPointLon=-81.33179) |
| ![](images/overlap_3.png) | **A47 F19**, 2026-06-17 to 2026-12-14 (15 dates)<br>[![](images/insarmaps/overlap_F19NisarA47.jpg)](http://149.165.153.50/start/34.6413/-83.5867/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_047_mintpy_2-2_20260617-20261214_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.72317&refPointLon=-83.43317) | **D127 F71**, 2026-06-23 to 2026-12-08 (13 dates)<br>[![](images/insarmaps/overlap_F71NisarD127.jpg)](http://149.165.153.50/start/34.6999/-84.2985/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_127_mintpy_2-2_20260623-20261208_repaired&colorscale=velocity&minScale=-20&maxScale=20&background=satellite&refPointLat=34.89120&refPointLon=-84.71505) |

| | Pair | Common area | Longest common period | Further common period |
|---|---|---|---|---|
| **1** | A47 F20 + D127 F70 | 39,200 km² | 2026-05-30 to 2026-12-08, 192 days | 2025-12-19 to 2026-04-24, 126 days |
| **2** | A119 F20 + D26 F70 | 39,600 km² | 2026-06-28 to 2026-12-07, 162 days | 2025-11-12 to 2025-12-30, 48 days |
| **3** | A47 F19 + D127 F71 | 36,500 km² | 2026-06-23 to 2026-12-08, 168 days | none |

- **1 is the best by far in time:** 318 days in two periods, at nearly the same area as 2. The D127 map shows only the second period; there is no whole-frame run of the first.
- **1 and 3 adjoin** (same tracks, north and south), and together cover 75,700 km² from 2026-06-23 to 2026-12-08.
- **A119 F19 + D26 F71 is nearly equal to 3:** 37,000 km² and 162 days, plus the 48 days of last winter, which have only 3 descending dates.

### What was tried

| Method | State | Result |
|---|---|---|
| GUNW screens as delivered | done, dolphin | the October pair shifts all later dates |
| GUNW screens without the October pair | done, MintPy on 8 frames and the 3 areas here | works; the ionosphere change across October stays in the data |
| Later start date | done, A47 F20 and D127 F70 | needed for the incoherent pairs |
| Split-spectrum from the images (`--iono-method split`) | done for A47 F20 only | as good as the GUNW screens on some steps, worse on others; same October error |
| October screens with the range curve removed | done, the 3 runs here | removes the error; velocities no better than with the pair left out. Not done for the whole frames |
| Split-spectrum across the winter gaps | coherence measured for A119 F20 | not possible: the images are incoherent across the gap. A119 F19, D127 F71 and D26 not measured |
| Own GUNWs across the gaps | not tried | not possible for the same reason |
| GUNWs reprocessed with one version | not available at the ASF | would remove the October error |

### ASF previews of the bad GUNWs

The preview image of the ASF (Vertex, "Visualizations") shows only the interferogram, on which the October pairs look fine. The ionosphere screen is on page 9 of the QA report PDF (Vertex, "Metadata" or the link below); the images here are that page: left the screen, right its uncertainty. The images link to the scene in Vertex; the QA report needs an Earthdata login.

A good pair for comparison:

| | |
|---|---|
| **D127 F70, 20261009-20261021**<br>[![](images/asf/F70D127_20261009_20261021_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_032_127_D_070_033_4000_SH_20261009T002649_20261009T002723_20261021T002649_20261021T002724_P05023_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_032_127_D_070_033_4000_SH_20261009T002649_20261009T002723_20261021T002649_20261021T002724_P05023_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_032_127_D_070_033_4000_SH_20261009T002649_20261009T002723_20261021T002649_20261021T002724_P05023_N_F_J_001/NISAR_L2_PR_GUNW_032_127_D_070_033_4000_SH_20261009T002649_20261009T002723_20261021T002649_20261021T002724_P05023_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_032_127_D_070_033_4000_SH_20261009T002649_20261009T002723_20261021T002649_20261021T002724_P05023_N_F_J_001/NISAR_L2_PR_GUNW_032_127_D_070_033_4000_SH_20261009T002649_20261009T002723_20261021T002649_20261021T002724_P05023_N_F_J_001_LATLON.png) |  |

**October 2026, failed screens.** Narrow stripes along the flight direction. The uncertainty is normal, so it does not reveal the error.

| | |
|---|---|
| **A47 F20, 20261015-20261027**<br>[![](images/asf/F20A47_20261015_20261027_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_047_A_020_034_4000_SH_20261015T104726_20261015T104801_20261027T104726_20261027T104801_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_047_A_020_034_4000_SH_20261015T104726_20261015T104801_20261027T104726_20261027T104801_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_047_A_020_034_4000_SH_20261015T104726_20261015T104801_20261027T104726_20261027T104801_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_047_A_020_034_4000_SH_20261015T104726_20261015T104801_20261027T104726_20261027T104801_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_047_A_020_034_4000_SH_20261015T104726_20261015T104801_20261027T104726_20261027T104801_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_047_A_020_034_4000_SH_20261015T104726_20261015T104801_20261027T104726_20261027T104801_P05036_N_F_J_001_LATLON.png) | **A47 F19, 20261015-20261027**<br>[![](images/asf/F19A47_20261015_20261027_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_047_A_019_034_4000_SH_20261015T104652_20261015T104727_20261027T104653_20261027T104727_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_047_A_019_034_4000_SH_20261015T104652_20261015T104727_20261027T104653_20261027T104727_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_047_A_019_034_4000_SH_20261015T104652_20261015T104727_20261027T104653_20261027T104727_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_047_A_019_034_4000_SH_20261015T104652_20261015T104727_20261027T104653_20261027T104727_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_047_A_019_034_4000_SH_20261015T104652_20261015T104727_20261027T104653_20261027T104727_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_047_A_019_034_4000_SH_20261015T104652_20261015T104727_20261027T104653_20261027T104727_P05036_N_F_J_001_LATLON.png) |
| **A119 F20, 20261020-20261101**<br>[![](images/asf/F20A119_20261020_20261101_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_119_A_020_034_4000_SH_20261020T103907_20261020T103942_20261101T103907_20261101T103942_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_119_A_020_034_4000_SH_20261020T103907_20261020T103942_20261101T103907_20261101T103942_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_119_A_020_034_4000_SH_20261020T103907_20261020T103942_20261101T103907_20261101T103942_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_119_A_020_034_4000_SH_20261020T103907_20261020T103942_20261101T103907_20261101T103942_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_119_A_020_034_4000_SH_20261020T103907_20261020T103942_20261101T103907_20261101T103942_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_119_A_020_034_4000_SH_20261020T103907_20261020T103942_20261101T103907_20261101T103942_P05036_N_F_J_001_LATLON.png) | **A119 F19, 20261020-20261101**<br>[![](images/asf/F19A119_20261020_20261101_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_119_A_019_034_4000_SH_20261020T103833_20261020T103908_20261101T103833_20261101T103908_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_119_A_019_034_4000_SH_20261020T103833_20261020T103908_20261101T103833_20261101T103908_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_119_A_019_034_4000_SH_20261020T103833_20261020T103908_20261101T103833_20261101T103908_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_119_A_019_034_4000_SH_20261020T103833_20261020T103908_20261101T103833_20261101T103908_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_119_A_019_034_4000_SH_20261020T103833_20261020T103908_20261101T103833_20261101T103908_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_119_A_019_034_4000_SH_20261020T103833_20261020T103908_20261101T103833_20261101T103908_P05036_N_F_J_001_LATLON.png) |
| **D127 F70, 20261021-20261102**<br>[![](images/asf/F70D127_20261021_20261102_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_127_D_070_034_4000_SH_20261021T002649_20261021T002724_20261102T002649_20261102T002724_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_127_D_070_034_4000_SH_20261021T002649_20261021T002724_20261102T002649_20261102T002724_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_127_D_070_034_4000_SH_20261021T002649_20261021T002724_20261102T002649_20261102T002724_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_127_D_070_034_4000_SH_20261021T002649_20261021T002724_20261102T002649_20261102T002724_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_127_D_070_034_4000_SH_20261021T002649_20261021T002724_20261102T002649_20261102T002724_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_127_D_070_034_4000_SH_20261021T002649_20261021T002724_20261102T002649_20261102T002724_P05036_N_F_J_001_LATLON.png) | **D127 F71, 20261021-20261102**<br>[![](images/asf/F71D127_20261021_20261102_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_127_D_071_034_4000_SH_20261021T002723_20261021T002757_20261102T002723_20261102T002758_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_127_D_071_034_4000_SH_20261021T002723_20261021T002757_20261102T002723_20261102T002758_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_127_D_071_034_4000_SH_20261021T002723_20261021T002757_20261102T002723_20261102T002758_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_127_D_071_034_4000_SH_20261021T002723_20261021T002757_20261102T002723_20261102T002758_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_127_D_071_034_4000_SH_20261021T002723_20261021T002757_20261102T002723_20261102T002758_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_127_D_071_034_4000_SH_20261021T002723_20261021T002757_20261102T002723_20261102T002758_P05036_N_F_J_001_LATLON.png) |
| **D26 F70, 20261014-20261026**<br>[![](images/asf/F70D26_20261014_20261026_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_026_D_070_034_4000_SH_20261014T001829_20261014T001904_20261026T001830_20261026T001904_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_026_D_070_034_4000_SH_20261014T001829_20261014T001904_20261026T001830_20261026T001904_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_026_D_070_034_4000_SH_20261014T001829_20261014T001904_20261026T001830_20261026T001904_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_026_D_070_034_4000_SH_20261014T001829_20261014T001904_20261026T001830_20261026T001904_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_026_D_070_034_4000_SH_20261014T001829_20261014T001904_20261026T001830_20261026T001904_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_026_D_070_034_4000_SH_20261014T001829_20261014T001904_20261026T001830_20261026T001904_P05036_N_F_J_001_LATLON.png) | **D26 F71, 20261014-20261026**<br>[![](images/asf/F71D26_20261014_20261026_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_033_026_D_071_034_4000_SH_20261014T001903_20261014T001938_20261026T001903_20261026T001938_P05036_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_033_026_D_071_034_4000_SH_20261014T001903_20261014T001938_20261026T001903_20261026T001938_P05036_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/L2_L_GUNW/NISAR_L2_PR_GUNW_033_026_D_071_034_4000_SH_20261014T001903_20261014T001938_20261026T001903_20261026T001938_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_026_D_071_034_4000_SH_20261014T001903_20261014T001938_20261026T001903_20261026T001938_P05036_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/L2_L_GUNW/NISAR_L2_PR_GUNW_033_026_D_071_034_4000_SH_20261014T001903_20261014T001938_20261026T001903_20261026T001938_P05036_N_F_J_001/NISAR_L2_PR_GUNW_033_026_D_071_034_4000_SH_20261014T001903_20261014T001938_20261026T001903_20261026T001938_P05036_N_F_J_001_LATLON.png) |

**Incoherent pairs.** Meaningless fringes and an uncertainty of 3 to 4 rad.

| | |
|---|---|
| **A47 F20, 20251101-20251125**<br>[![](images/asf/F20A47_20251101_20251125_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_004_047_A_020_006_4000_SH_20251101T104727_20251101T104802_20251125T104728_20251125T104803_P05023_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_004_047_A_020_006_4000_SH_20251101T104727_20251101T104802_20251125T104728_20251125T104803_P05023_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_004_047_A_020_006_4000_SH_20251101T104727_20251101T104802_20251125T104728_20251125T104803_P05023_N_F_J_001/NISAR_L2_PR_GUNW_004_047_A_020_006_4000_SH_20251101T104727_20251101T104802_20251125T104728_20251125T104803_P05023_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_004_047_A_020_006_4000_SH_20251101T104727_20251101T104802_20251125T104728_20251125T104803_P05023_N_F_J_001/NISAR_L2_PR_GUNW_004_047_A_020_006_4000_SH_20251101T104727_20251101T104802_20251125T104728_20251125T104803_P05023_N_F_J_001_LATLON.png) | **A47 F20, 20251125-20251207**<br>[![](images/asf/F20A47_20251125_20251207_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_006_047_A_020_007_4000_SH_20251125T104728_20251125T104803_20251207T104728_20251207T104803_P05023_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_006_047_A_020_007_4000_SH_20251125T104728_20251125T104803_20251207T104728_20251207T104803_P05023_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_006_047_A_020_007_4000_SH_20251125T104728_20251125T104803_20251207T104728_20251207T104803_P05023_N_F_J_001/NISAR_L2_PR_GUNW_006_047_A_020_007_4000_SH_20251125T104728_20251125T104803_20251207T104728_20251207T104803_P05023_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_006_047_A_020_007_4000_SH_20251125T104728_20251125T104803_20251207T104728_20251207T104803_P05023_N_F_J_001/NISAR_L2_PR_GUNW_006_047_A_020_007_4000_SH_20251125T104728_20251125T104803_20251207T104728_20251207T104803_P05023_N_F_J_001_LATLON.png) |
| **A47 F20, 20251207-20251219**<br>[![](images/asf/F20A47_20251207_20251219_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_007_047_A_020_008_4000_SH_20251207T104728_20251207T104803_20251219T104729_20251219T104804_P05023_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_007_047_A_020_008_4000_SH_20251207T104728_20251207T104803_20251219T104729_20251219T104804_P05023_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_007_047_A_020_008_4000_SH_20251207T104728_20251207T104803_20251219T104729_20251219T104804_P05023_N_F_J_001/NISAR_L2_PR_GUNW_007_047_A_020_008_4000_SH_20251207T104728_20251207T104803_20251219T104729_20251219T104804_P05023_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_007_047_A_020_008_4000_SH_20251207T104728_20251207T104803_20251219T104729_20251219T104804_P05023_N_F_J_001/NISAR_L2_PR_GUNW_007_047_A_020_008_4000_SH_20251207T104728_20251207T104803_20251219T104729_20251219T104804_P05023_N_F_J_001_LATLON.png) | **D127 F70, 20260424-20260518**<br>[![](images/asf/F70D127_20260424_20260518_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_018_127_D_070_020_4000_SH_20260424T002655_20260424T002730_20260518T002654_20260518T002729_P05023_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_018_127_D_070_020_4000_SH_20260424T002655_20260424T002730_20260518T002654_20260518T002729_P05023_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_018_127_D_070_020_4000_SH_20260424T002655_20260424T002730_20260518T002654_20260518T002729_P05023_N_F_J_001/NISAR_L2_PR_GUNW_018_127_D_070_020_4000_SH_20260424T002655_20260424T002730_20260518T002654_20260518T002729_P05023_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_018_127_D_070_020_4000_SH_20260424T002655_20260424T002730_20260518T002654_20260518T002729_P05023_N_F_J_001/NISAR_L2_PR_GUNW_018_127_D_070_020_4000_SH_20260424T002655_20260424T002730_20260518T002654_20260518T002729_P05023_N_F_J_001_LATLON.png) |
| **D127 F70, 20260518-20260530**<br>[![](images/asf/F70D127_20260518_20260530_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_020_127_D_070_021_4000_SH_20260518T002654_20260518T002729_20260530T002654_20260530T002728_P05023_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_020_127_D_070_021_4000_SH_20260518T002654_20260518T002729_20260530T002654_20260530T002728_P05023_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_020_127_D_070_021_4000_SH_20260518T002654_20260518T002729_20260530T002654_20260530T002728_P05023_N_F_J_001/NISAR_L2_PR_GUNW_020_127_D_070_021_4000_SH_20260518T002654_20260518T002729_20260530T002654_20260530T002728_P05023_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_020_127_D_070_021_4000_SH_20260518T002654_20260518T002729_20260530T002654_20260530T002728_P05023_N_F_J_001/NISAR_L2_PR_GUNW_020_127_D_070_021_4000_SH_20260518T002654_20260518T002729_20260530T002654_20260530T002728_P05023_N_F_J_001_LATLON.png) |  |

**To watch.**

| | |
|---|---|
| **D127 F70, 20260530-20260611**<br>[![](images/asf/F70D127_20260530_20260611_qa.jpg)](https://search.asf.alaska.edu/#/?searchType=List%20Search&searchList=NISAR_L2_PR_GUNW_021_127_D_070_022_4000_SH_20260530T002654_20260530T002728_20260611T002653_20260611T002728_P05023_N_F_J_001&resultsLoaded=true&granule=NISAR_L2_PR_GUNW_021_127_D_070_022_4000_SH_20260530T002654_20260530T002728_20260611T002653_20260611T002728_P05023_N_F_J_001)<br>[QA report](https://nisar.asf.earthdatacloud.nasa.gov/NISAR/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_021_127_D_070_022_4000_SH_20260530T002654_20260530T002728_20260611T002653_20260611T002728_P05023_N_F_J_001/NISAR_L2_PR_GUNW_021_127_D_070_022_4000_SH_20260530T002654_20260530T002728_20260611T002653_20260611T002728_P05023_N_F_J_001_QA_REPORT.pdf), [interferogram preview](https://nisar.asf.earthdatacloud.nasa.gov/BROWSE/NISAR_L2_GUNW_PROVISIONAL_V1/NISAR_L2_PR_GUNW_021_127_D_070_022_4000_SH_20260530T002654_20260530T002728_20260611T002653_20260611T002728_P05023_N_F_J_001/NISAR_L2_PR_GUNW_021_127_D_070_022_4000_SH_20260530T002654_20260530T002728_20260611T002653_20260611T002728_P05023_N_F_J_001_LATLON.png) |  |

## Runs

| Project | Pixels | Dates | Run time (wrapped, unwrap, timeseries, he5) | Peak memory |
|---|---|---|---|---|
| HotSpringsBigNisarA47 | 3647 x 4867 | 29 | 43 min, 7 min, 4 min, 8 min | 81 GB |
| HotSpringsBigNisarA119 | 3647 x 4867 | 13 | 25 min, 4 min, 2 min, 5 min | 58 GB |
| HotSpringsBigNisarD127 | 3647 x 4867 | 15 | 30 min, 5 min, 2 min, 5 min | 72 GB |
| HotSpringsBigWinterNisarD127 | 3647 x 4867 | 13 | 25 min, 4 min, 2 min, 4 min | 58 GB |

Dolphin with window 13x13, strides 3x3, ministack 15, OPERA troposphere correction, GUNW ionosphere correction, linear deramp. The peak memory is the largest single process, during unwrapping.

## Commands

The three runs and the winter run differ in the parent (track and frame), the dates and the excluded pair; the later ones redo the HDF-EOS5 file with the pair repaired, and then left out again, which is the final version.

```
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBig --stack AppalachiaF20NisarA47 --resolution vfine --start-date 20251219 --end-date 20261214 --dolphin.ionosphericDelay.excludeDate12 20261015_20261027 --sleep 200
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBig --stack AppalachiaF20NisarA119 --resolution vfine --start-date 20260622 --end-date 20261207 --dolphin.ionosphericDelay.excludeDate12 20261020_20261101
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBig --stack AppalachiaF70NisarD127 --resolution vfine --start-date 20260530 --end-date 20261208 --dolphin.ionosphericDelay.excludeDate12 20261021_20261102
minsarIsce3App.bash 35.657:36.125,-83.296:-82.510 HotSpringsBigWinter --stack AppalachiaF70NisarD127 --resolution vfine --start-date 20251026 --end-date 20260424 --iono-method gunw
minsarIsce3App.bash $TE/HotSpringsBigNisarA47.template --stack AppalachiaF20NisarA47 --dostep dolphin_2_he5 --dolphin.ionosphericDelay.excludeDate12 no --dolphin.ionosphericDelay.repairDate12 20261015_20261027
minsarIsce3App.bash $TE/HotSpringsBigNisarA119.template --stack AppalachiaF20NisarA119 --dostep dolphin_2_he5 --dolphin.ionosphericDelay.excludeDate12 no --dolphin.ionosphericDelay.repairDate12 20261020_20261101
minsarIsce3App.bash $TE/HotSpringsBigNisarD127.template --stack AppalachiaF70NisarD127 --dostep dolphin_2_he5 --dolphin.ionosphericDelay.excludeDate12 no --dolphin.ionosphericDelay.repairDate12 20261021_20261102
minsarIsce3App.bash $TE/HotSpringsBigNisarA47.template --stack AppalachiaF20NisarA47 --start ingest_insarmaps --end upload
minsarIsce3App.bash $TE/HotSpringsBigNisarA119.template --stack AppalachiaF20NisarA119 --start ingest_insarmaps --end upload
minsarIsce3App.bash $TE/HotSpringsBigNisarD127.template --stack AppalachiaF70NisarD127 --start ingest_insarmaps --end upload
minsarIsce3App.bash $TE/HotSpringsBigNisarA47.template --stack AppalachiaF20NisarA47 --start dolphin_2_he5 --end upload --dolphin.ionosphericDelay.excludeDate12 20261015_20261027 --dolphin.ionosphericDelay.repairDate12 no
minsarIsce3App.bash $TE/HotSpringsBigNisarA119.template --stack AppalachiaF20NisarA119 --start dolphin_2_he5 --end upload --dolphin.ionosphericDelay.excludeDate12 20261020_20261101 --dolphin.ionosphericDelay.repairDate12 no
minsarIsce3App.bash $TE/HotSpringsBigNisarD127.template --stack AppalachiaF70NisarD127 --start dolphin_2_he5 --end upload --dolphin.ionosphericDelay.excludeDate12 20261021_20261102 --dolphin.ionosphericDelay.repairDate12 no
```

## Detailed conclusions

- **A47:** broad patches of about ±5 cm/yr, 5 to 10 km wide. No data south-east of the frame edge; the red line along it is an edge artifact.
- **A119:** covers nearly the whole area, but with patches beyond ±10 cm/yr and a texture that follows the slopes. It has 5.5 months of data.
- **D127:** a band below -10 cm/yr across the centre and one along the eastern edge, where the frame ends.
- **Comparison:** the tracks look from different directions, so equal velocities are not expected, but A47 and A119 are both ascending and should be similar. They are similar only weakly (correlation 0.4 over the same dates), and what they share is not steady. Over 6 months a leftover of 5 cm is 10 cm/yr.
- **Other frames:** the 8 whole-frame MintPy runs, with the October pair left out and repaired, are in [Appalachia_landslides](../Appalachia_landslides/README.md#whole-frame-mintpy-runs-with-ionosphere-correction).
- **Open questions:**
  - What causes the patterns of June to December 2026.
  - Whether images of two winters are coherent, which would link the dates of last winter.
  - Whether other NISAR projects have the same October error: it follows the product version, so any frame with images on both sides of the change is likely affected.
