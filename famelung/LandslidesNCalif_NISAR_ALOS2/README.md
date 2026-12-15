# Boulder Creek and Graham landslides: ALOS-2 D169 vs NISAR (Northern California)

## Summary

The Boulder Creek and Graham landslides were processed with ALOS-2 (descending track 169, 2015-2025) and with NISAR GSLCs plus Dolphin (tracks D71 and A135), once for the dates before the NISAR gap in the ASF archive (2025-10 to 2026-01) and once after it (2026-06 to 2026-12). The Boulder Creek landslide shows in ALOS-2 and in NISAR A135 2026; the 2025 NISAR series are noise, and the NISAR 2026 series carry regional gradients of several cm/yr.

## Conclusion

NISAR can see the Boulder Creek landslide with 14 dates in six months, but not yet reliably: the D71 sign disagrees with ALOS-2 at the landslide, and the regional gradients hide the Graham landslide. The 3-4 date series before the gap are not usable. The ASF has only 18 (A135) and 16 (D71) SLC dates of a 32-cycle record; more dates follow when the ASF reprocesses.

## Runs

| Site | AOI | ALOS-2 | NISAR 2025 | NISAR 2026 |
|---|---|---|---|---|
| Boulder Creek | 39.99:40.13,-123.59:-123.41 | BoulderCreekSlideAlos2D169 | BoulderCreekSlideEarlyNisarD71, BoulderCreekSlideEarlyNisarA135 | BoulderCreekSlideNisarD71, BoulderCreekSlideNisarA135 |
| Graham | 40.6:40.8,-123.97:-123.72 | GrahamSlideAlos2D169 | GrahamSlideEarlyNisarD71, GrahamSlideEarlyNisarA135 | GrahamSlideNisarD71, GrahamSlideNisarA135 |

- **ALOS-2:** stripmap frame 2800, 148 dates (2015-02-25 to 2025-05-07), MiaplPy with a 11 (range) x 77 (azimuth) window, Delaunay network with 4 connections, minimum temporal coherence 0.55, whirlwind unwrapping, linear deramp.
- **NISAR:** GSLC frequency A, AOI-only download, Dolphin with half-window 12x12 (window 25x25) and strides 6x6, whirlwind unwrapping, OPERA troposphere correction, ionosphere correction from the GUNW products.
- **NISAR dates:** 2025: A135 20251119, 20251213, 20251225, 20260106; D71 20251022, 20251115, 20260102. 2026: A135 20260623 to 20261208 (14 dates); D71 20260619 to 20261204 (13 dates).
- **Why two periods:** the ASF has no GUNW pair across 2026-01 to 2026-06, so the ionosphere correction cannot link the two periods (an all-dates run stopped on this: `No GUNW pair connects these GSLC dates`).

## Commands

The ALOS-2 runs reuse the track 169 stack and start at MiaplPy; the NISAR runs differ in the pass (`--flight-dir`) and the date range (2025: `--start-date 20251001 --end-date 20260131`, 2026: `--start-date 20260601`).

```
minsarApp.bash 39.99:40.13,-123.59:-123.41 BoulderCreekSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 77 --range-window 11 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
minsarApp.bash 40.6:40.8,-123.97:-123.72 GrahamSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 77 --range-window 11 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
minsarIsce3App.bash 39.99:40.13,-123.59:-123.41 BoulderCreekSlideEarly --platform NISAR --flight-dir asc --start-date 20251001 --end-date 20260131
minsarIsce3App.bash 39.99:40.13,-123.59:-123.41 BoulderCreekSlideEarly --platform NISAR --flight-dir desc --start-date 20251001 --end-date 20260131
minsarIsce3App.bash 40.6:40.8,-123.97:-123.72 GrahamSlideEarly --platform NISAR --flight-dir asc --start-date 20251001 --end-date 20260131
minsarIsce3App.bash 40.6:40.8,-123.97:-123.72 GrahamSlideEarly --platform NISAR --flight-dir desc --start-date 20251001 --end-date 20260131
minsarIsce3App.bash 39.99:40.13,-123.59:-123.41 BoulderCreekSlide --platform NISAR --flight-dir asc --start-date 20260601
minsarIsce3App.bash 39.99:40.13,-123.59:-123.41 BoulderCreekSlide --platform NISAR --flight-dir desc --start-date 20260601
minsarIsce3App.bash 40.6:40.8,-123.97:-123.72 GrahamSlide --platform NISAR --flight-dir asc --start-date 20260601
minsarIsce3App.bash 40.6:40.8,-123.97:-123.72 GrahamSlide --platform NISAR --flight-dir desc --start-date 20260601
```

## Descending: ALOS-2 vs NISAR D71

All images use the same color scale (-5 to +5 cm/yr line-of-sight velocity) and the same view per site, made by `scripts/make_images.bash`. ALOS-2 and NISAR have different references and time spans, so only the pattern is comparable, not the absolute level.

| Site | ALOS-2 D169, 2015-02 to 2025-05 (148 dates) | NISAR D71 2025, 2025-10 to 2026-01 (3 dates) | NISAR D71 2026, 2026-06 to 2026-12 (13 dates) |
|---|---|---|---|
| Boulder Creek | ![](images/insarmaps/boulder_alos2_d169.jpg)<br>[insarmaps](http://149.165.153.50/start/40.0600/-123.5000/11.7?flyToDatasetCenter=false&startDataset=ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4015W12363_N4015W12338_N3997W12338_N3997W12363&autoColorScale=false&minScale=-5&maxScale=5) | ![](images/insarmaps/boulder_nisar_d71_2025.jpg)<br>[insarmaps](http://149.165.153.50/start/40.0600/-123.5000/11.7?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20251022-20260102_N3999W12359_N4013W12359_N4013W12341_N3999W12341&autoColorScale=false&minScale=-5&maxScale=5) | ![](images/insarmaps/boulder_nisar_d71_2026.jpg)<br>[insarmaps](http://149.165.153.50/start/40.0600/-123.5000/11.7?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20260619-XXXXXXXX_N3999W12359_N4013W12359_N4013W12341_N3999W12341&autoColorScale=false&minScale=-5&maxScale=5) |
| Graham | ![](images/insarmaps/graham_alos2_d169.jpg)<br>[insarmaps](http://149.165.153.50/start/40.7000/-123.8450/11.2?flyToDatasetCenter=false&startDataset=ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4081W12388_N4081W12368_N4058W12368_N4058W12388&autoColorScale=false&minScale=-5&maxScale=5) | ![](images/insarmaps/graham_nisar_d71_2025.jpg)<br>[insarmaps](http://149.165.153.50/start/40.7000/-123.8450/11.2?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20251022-20260102_N4060W12397_N4080W12397_N4080W12372_N4060W12372&autoColorScale=false&minScale=-5&maxScale=5) | ![](images/insarmaps/graham_nisar_d71_2026.jpg)<br>[insarmaps](http://149.165.153.50/start/40.7000/-123.8450/11.2?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20260619-XXXXXXXX_N4060W12397_N4080W12397_N4080W12372_N4060W12372&autoColorScale=false&minScale=-5&maxScale=5) |

## Ascending: NISAR A135

ALOS-2 has no ascending run, so the ascending NISAR images stand alone.

| Site | NISAR A135 2025, 2025-11 to 2026-01 (4 dates) | NISAR A135 2026, 2026-06 to 2026-12 (14 dates) |
|---|---|---|
| Boulder Creek | ![](images/insarmaps/boulder_nisar_a135_2025.jpg)<br>[insarmaps](http://149.165.153.50/start/40.0600/-123.5000/11.7?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20251119-20260106_N3999W12359_N4013W12359_N4013W12341_N3999W12341&autoColorScale=false&minScale=-5&maxScale=5) | ![](images/insarmaps/boulder_nisar_a135_2026.jpg)<br>[insarmaps](http://149.165.153.50/start/40.0600/-123.5000/11.7?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20260623-XXXXXXXX_N3999W12359_N4013W12359_N4013W12341_N3999W12341&autoColorScale=false&minScale=-5&maxScale=5) |
| Graham | ![](images/insarmaps/graham_nisar_a135_2025.jpg)<br>[insarmaps](http://149.165.153.50/start/40.7000/-123.8450/11.2?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20251119-20260106_N4060W12397_N4080W12397_N4080W12372_N4060W12372&autoColorScale=false&minScale=-5&maxScale=5) | ![](images/insarmaps/graham_nisar_a135_2026.jpg)<br>[insarmaps](http://149.165.153.50/start/40.7000/-123.8450/11.2?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20260623-XXXXXXXX_N4060W12397_N4080W12397_N4080W12372_N4060W12372&autoColorScale=false&minScale=-5&maxScale=5) |

## NISAR data in the ASF archive

NISAR repeats every 12 days, so a track has about 32 acquisitions by now. For the Boulder Creek AOI the ASF holds raw data (RRSD) for 32 dates on A135 but SLC products (RSLC/GSLC) for 18; D71 has 16 SLC dates and the raw catalog starts only in 2026-06. The missing A135 SLC dates are 20251201 and every cycle from 20260118 to 20260611. All products have one mode (40+5 MHz, HH+HV), so no other observation mode adds dates. For Kīlauea the same raw dates were processed, so its tracks have 31 SLC dates.

From the NASA Earthdata and ASF pages (summaries only, not read in full): provisional products start with acquisitions of 2026-06-17, data from before 2026-10-21 are to be reprocessed later, and there was an instrument data gap from 2026-07-27 to 2026-08-10 (no 20260729 on A135, no 20260806 on D71).

## Velocity statistics

Linear fit of the displacement time series over all valid pixels (`scripts/velocity_stats.py`), LOS velocity in cm/yr.

| Run | Dates | Span (yr) | 2nd percentile | Median | 98th percentile |
|---|---|---|---|---|---|
| Boulder Creek ALOS-2 D169 | 148 | 10.2 | -2.7 | -0.4 | 0.8 |
| Boulder Creek NISAR A135 2025 | 4 | 0.13 | -33.5 | -2.1 | 21.8 |
| Boulder Creek NISAR D71 2025 | 3 | 0.20 | -16.7 | 2.9 | 19.9 |
| Boulder Creek NISAR A135 2026 | 14 | 0.46 | -3.5 | 2.5 | 7.9 |
| Boulder Creek NISAR D71 2026 | 13 | 0.46 | -8.6 | -1.3 | 4.6 |
| Graham ALOS-2 D169 | 148 | 10.2 | -4.8 | 0.0 | 1.5 |
| Graham NISAR A135 2025 | 4 | 0.13 | -38.4 | -3.6 | 27.1 |
| Graham NISAR D71 2025 | 3 | 0.20 | -42.6 | -21.6 | 0.0 |
| Graham NISAR A135 2026 | 14 | 0.46 | -5.4 | 0.9 | 9.3 |
| Graham NISAR D71 2026 | 13 | 0.46 | -14.8 | -4.8 | 12.3 |

## Detailed conclusions

- **ALOS-2 D169:** both landslides stand out in the 10-year velocity (Boulder Creek: the elongated feature in the centre and a smaller one to the south, below -5 cm/yr; Graham: several patches on the west side and in the south). The rest of the scene is flat; this is the reference for the NISAR runs.
- **NISAR 2025 (before the gap):** 3 and 4 dates over 1.5 to 2.4 months. The velocity is extrapolated to cm/yr from two or three interferograms (2nd to 98th percentile of -17 to +22 cm/yr at Boulder Creek, -43 to +27 at Graham) and the images are speckled noise with many masked pixels. Not usable for the landslides.
- **NISAR A135 2026:** the Boulder Creek landslide appears with the same shape and sign as in ALOS-2 (below -5 cm/yr), as do the small features to the north-west and south-east. A regional gradient of several cm/yr runs across the scene (positive in the west, negative in the north-east) and is of the same size as the landslide signal at the edges of the color scale. Graham shows some of the ALOS-2 patches (centre-left and south-east) but the gradient is stronger than the signal.
- **NISAR D71 2026:** the Boulder Creek landslide appears with the opposite sign to ALOS-2 (above +5 cm/yr, while ALOS-2 D169 has the same look direction and shows below -5), and there is a strong north-west to south-east gradient. At Graham an east-west gradient of more than 10 cm/yr (west above +5, east below -5) covers the whole AOI and the landslide patches are not visible. This is the least reliable run.
- **Gradients in the NISAR 2026 series:** they are of large scale (several km) and 6 months long, so they are residual atmosphere, ionosphere or orbit errors, not deformation. The runs use OPERA troposphere and GUNW ionosphere corrections and no ramp removal; the ALOS-2 runs apply a linear deramp. The ramp setting for NISAR has not been tested.
- **Open questions:** whether the D71 sign flip at Boulder Creek is a real difference between the 6-month and 10-year motion (the landslide may have reversed or accelerated), a sign convention in the NISAR product conversion, or a reference-point effect; whether a linear deramp removes the gradients; whether the GUNW ionosphere helps or adds noise for such short series (a rerun with `--iono-method no` would show); and what the ASF reprocessing (the planned fill of 2026-01 to 2026-06) will add. ALOS-2 track 170 commands exist in `slides1.bash` but were not run.
