# Landslides in Northern California: Boulder Creek, Graham and Mendocino National Forest

## Summary

The Boulder Creek and Graham landslides were processed with ALOS-2 (descending track 169, 2015-2025) and with NISAR GSLCs plus Dolphin (tracks D71 and A135), once for the dates before the NISAR gap in the ASF archive (2025-10 to 2026-01) and once after it (2026-06 to 2026-12). The Boulder Creek landslide shows in ALOS-2 and in NISAR A135 2026; the 2025 NISAR series are noise, and the NISAR 2026 series carry regional gradients of several cm/yr. The full ALOS-2 frames of tracks 169 and 170 (MintPy, 70x12 looks, ionosphere correction) were added. Two NISAR D143 runs in the Mendocino National Forest (30 dates, 2025-10 to 2026-12) were processed; six zoom-ins show landslide bodies with 10 to 40 cm of displacement. The ascending track to combine with D143 is A135: frame 21 for the South, frame 22 for the North.

## Conclusion

NISAR can see the Boulder Creek landslide with 14 dates in six months, but not yet reliably: the D71 sign disagrees with ALOS-2 at the landslide, and the regional gradients hide the Graham landslide. The 3-4 date series before the gap are not usable. The ASF has only 18 (A135) and 16 (D71) SLC dates of a 32-cycle record; more dates follow when the ASF reprocesses.

In the Mendocino National Forest the NISAR D143 runs show clear landslide shapes (Black Butte, Plaskett, Blue Slides, Sheet Iron, Lake Pillsbury) with line-of-sight displacement of 10 to 40 cm in 13 months for five of them; the overview images are dominated by regional gradients. At frame scale the MintPy velocities are flat except for the north-east corner of D169 and subsidence-like patches in the south-east of both tracks.

For vertical and horizontal deformation, Mendocino South is covered almost continuously for 12.5 months by A135 F21 and D143 F69. Mendocino North needs A135 F22, which has GUNWs for a usable series only from 2026-06-23 (5.5 months); a longer series with the split-spectrum ionosphere looks possible and has to be tested.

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

## ALOS-2 vs NISAR D71 and A135

All images use the same color scale (-10 to +10 cm/yr line-of-sight velocity), the same view per site and the reference point of the ALOS-2 run, made by `scripts/make_images.bash`. ALOS-2 and NISAR have different references and time spans, so only the pattern is comparable, not the absolute level. ALOS-2 has no ascending run, so the ascending NISAR images stand alone.

| Site | ALOS-2 D169, 2015-02 to 2025-05 (148 dates) | NISAR D71 2026, 2026-06 to 2026-12 (13 dates) | NISAR A135 2026, 2026-06 to 2026-12 (14 dates) |
|---|---|---|---|
| Boulder Creek | [![](images/insarmaps/boulder_alos2_d169.jpg)](http://149.165.153.50/start/40.0443/-123.4697/12.6786?startDataset=ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4015W12363_N4015W12338_N3997W12338_N3997W12363&flyToDatasetCenter=false&colorscale=velocity&background=satellite&contours=true&minScale=-10&maxScale=10&refPointLat=40.07418&refPointLon=-123.48395) | [![](images/insarmaps/boulder_nisar_d71_2026.jpg)](http://149.165.153.50/start/40.0443/-123.4697/12.6786?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20260619-XXXXXXXX_N3999W12359_N4013W12359_N4013W12341_N3999W12341&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.07418&refPointLon=-123.48395&background=satellite) | [![](images/insarmaps/boulder_nisar_a135_2026.jpg)](http://149.165.153.50/start/40.0443/-123.4697/12.6786?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20260623-XXXXXXXX_N3999W12359_N4013W12359_N4013W12341_N3999W12341&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.07418&refPointLon=-123.48395&background=satellite) |
| Graham | [![](images/insarmaps/graham_alos2_d169.jpg)](http://149.165.153.50/start/40.6773/-123.7831/12.3595?flyToDatasetCenter=false&startDataset=ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4081W12388_N4081W12368_N4058W12368_N4058W12388&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.67066&refPointLon=-123.81673&pixelSize=4.6) | [![](images/insarmaps/graham_nisar_d71_2026.jpg)](http://149.165.153.50/start/40.6773/-123.7831/12.3595?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20260619-XXXXXXXX_N4060W12397_N4080W12397_N4080W12372_N4060W12372&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.67066&refPointLon=-123.81673&pixelSize=4.6) | [![](images/insarmaps/graham_nisar_a135_2026.jpg)](http://149.165.153.50/start/40.6773/-123.7831/12.3595?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20260623-XXXXXXXX_N4060W12397_N4080W12397_N4080W12372_N4060W12372&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.67066&refPointLon=-123.81673&pixelSize=4.6) |

Short NISAR series before the gap (D71 2025-10 to 2026-01, 3 dates; A135 2025-11 to 2026-01, 4 dates), same view and color scale:

- Boulder Creek: [NISAR D71 2025](http://149.165.153.50/start/40.0443/-123.4697/12.6786?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20251022-20260102_N3999W12359_N4013W12359_N4013W12341_N3999W12341&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.07418&refPointLon=-123.48395&background=satellite), [NISAR A135 2025](http://149.165.153.50/start/40.0443/-123.4697/12.6786?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20251119-20260106_N3999W12359_N4013W12359_N4013W12341_N3999W12341&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.07418&refPointLon=-123.48395&background=satellite)
- Graham: [NISAR D71 2025](http://149.165.153.50/start/40.6773/-123.7831/12.3595?flyToDatasetCenter=false&startDataset=NISAR_desc_071_dolphin_25-25_6-6_20251022-20260102_N4060W12397_N4080W12397_N4080W12372_N4060W12372&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.67066&refPointLon=-123.81673&pixelSize=4.6), [NISAR A135 2025](http://149.165.153.50/start/40.6773/-123.7831/12.3595?flyToDatasetCenter=false&startDataset=NISAR_asc_135_dolphin_25-25_6-6_20251119-20260106_N4060W12397_N4080W12397_N4080W12372_N4060W12372&colorscale=velocity&minScale=-10&maxScale=10&contours=true&refPointLat=40.67066&refPointLon=-123.81673&pixelSize=4.6)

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
| Mendocino South NISAR D143 vvfine | 30 | 1.12 | -7.7 | -0.7 | 6.7 |
| Mendocino North NISAR D143 vvfine | 30 | 1.12 | -8.2 | 0.9 | 9.2 |

## Mendocino National Forest

### Landslides

Six landslides in two AOIs of the Mendocino National Forest (MendocinoNF), from the vvfine runs of NISAR descending track 143, frame 69 (30 dates, 2025-10-27 to 2026-12-09). Black Butte and Plaskett are in North, the others in South. All images use -25 to +25 cm/yr and contours every 10 m, each with its own reference point (`scripts/make_images_mendocino_zoom.bash`).

| Black Butte | Plaskett |
|---|---|
| [![](images/insarmaps/mendocino_blackbutte.jpg)](http://149.165.153.50/start/39.7525/-122.9576/13.4890?startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3955W12324_N3992W12324_N3992W12251_N3955W12251&flyToDatasetCenter=false&refPointLat=39.75752&refPointLon=-122.97037&colorscale=velocity&background=satellite&contours=true&minScale=-25&maxScale=25) | [![](images/insarmaps/mendocino_plaskett.jpg)](http://149.165.153.50/start/39.7553/-122.8239/14.4861?startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3955W12324_N3992W12324_N3992W12251_N3955W12251&flyToDatasetCenter=false&refPointLat=39.75752&refPointLon=-122.97037&colorscale=velocity&background=satellite&contours=true&minScale=-25&maxScale=25) |

| Blue Slides | Sheet Iron |
|---|---|
| [![](images/insarmaps/mendocino_blueslides.jpg)](http://149.165.153.50/start/39.3259/-122.7669/13.8190?startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3912W12324_N3955W12324_N3955W12251_N3912W12251&flyToDatasetCenter=false&refPointLat=39.38817&refPointLon=-122.77548&colorscale=velocity&opacity=79&background=satellite&contours=true&minScale=-25&maxScale=25) | [![](images/insarmaps/mendocino_sheetiron.jpg)](http://149.165.153.50/start/39.4673/-122.6988/13.7086?startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3912W12324_N3955W12324_N3955W12251_N3912W12251&flyToDatasetCenter=false&refPointLat=39.43851&refPointLon=-123.01126&colorscale=velocity&opacity=50&background=streets&contours=true&minScale=-25&maxScale=25) |

| Sheet Iron 2 | Lake Pillsbury, the slides |
|---|---|
| [![](images/insarmaps/mendocino_sheetiron2.jpg)](http://149.165.153.50/start/39.4658/-122.7212/13.3975?startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3912W12324_N3955W12324_N3955W12251_N3912W12251&flyToDatasetCenter=false&refPointLat=39.38817&refPointLon=-122.77548&colorscale=velocity&opacity=79&background=satellite&contours=true&minScale=-25&maxScale=25) | [![](images/insarmaps/mendocino_lakepillsbury.jpg)](http://149.165.153.50/start/39.4344/-122.9966/12.9693?startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3912W12324_N3955W12324_N3955W12251_N3912W12251&flyToDatasetCenter=false&refPointLat=39.43851&refPointLon=-123.01126&colorscale=velocity&background=streets&contours=true&minScale=-25&maxScale=25) |

### Ascending and descending coverage

A135 is the only ascending NISAR track that covers the two AOIs (A34 touches 3% of the North). Its frame boundary runs through them, so each AOI has its own ascending frame; D143 F69 covers both. Data at the ASF on 2026-12-23, made by `scripts/mendocino_coverage.py`.

![](images/mendocino_frames.png)

![](images/mendocino_availability.png)

| AOI | Ascending | Descending | Common period | Images (ascending / descending) | Landslides |
|---|---|---|---|---|---|
| **South** | **A135 F21**, covers 99% | D143 F69, 100% | 2025-11-19 to 2026-12-09, 12.5 months | 32 / 28 | Blue Slides, Sheet Iron (2), Lake Pillsbury |
| **North** | **A135 F22**, covers 100% | D143 F69, 96% | 2026-06-23 to 2026-12-09, 5.5 months | 14 / 13 | Black Butte, Plaskett |

- **F21 cannot replace F22 in the North:** it covers only the south-eastern 18% and neither of the two landslides.
- **F22 has a gap from 2026-01-06 to 2026-06-23.** The 4 images before it are linked by GUNWs among themselves, but not to the later ones.
- **The gap may be bridged without GUNWs,** with the split-spectrum ionosphere (`--iono-method split`): 2025-12-13 to 2026-06-23 has a coherence of 0.37 (noise 0.04), measured on F21, which has images on both sides, in the South AOI (`scripts/mendocino_gap_coherence.py`). It depends on the winter date: 2026-01-06 to 2026-06-23 has 0.15. This is not yet shown for F22, and unwrapping across 5.5 months can fail on the fast slides.
- **Late October 2026:** the ionosphere screens of the GUNW pairs 20261021_20261102 (A135) and 20261010_20261022 (D143) are wrong and have to be repaired or left out. The two D143 runs below were made without this.

The ascending run uses frame 21 only, for the South at 15 m (`vfine`), over the 32 dates that the GUNWs link. The North stays without an ascending series for now.

```
minsarIsce3App.bash 39.123:39.55,-123.243:-122.512 MendocinoNFSouth --stack NorthCalifF21NisarA135 --resolution vfine --end-date 20261208 --iono-method gunw --dolphin.ionosphericDelay.repairDate12 20261021_20261102
```

### Overview

Two AOIs, South (39.123:39.55, -123.243:-122.512) and North (39.55:39.917, -123.243:-122.512), 1.12 yr of data. GSLCs processed with Dolphin (frequency A, window 13x13, strides 1x1), whirlwind unwrapping, same stack for both sites. The images use -10 to +10 cm/yr, one view per site and one reference point per site (`scripts/common_reference.py`, temporal coherence of at least 0.9), made by `scripts/make_images_nisar_d143.bash`.

```
minsarIsce3App.bash 39.123:39.55,-123.243:-122.512 MendocinoNFSouth --flight-dir desc --platform NISAR --asf.relativeOrbit 143 --asf.frame 69 --stack NorthCalifF69NisarD143 --resolution vvfine
minsarIsce3App.bash 39.55:39.917,-123.243:-122.512 MendocinoNFNorth --flight-dir desc --platform NISAR --asf.relativeOrbit 143 --asf.frame 69 --stack NorthCalifF69NisarD143 --resolution vvfine
```

| MendocinoNFSouth | MendocinoNFNorth |
|---|---|
| [![](images/insarmaps/mendocino_south_vvfine.jpg)](http://149.165.153.50/start/39.3363/-122.8767/10.2?flyToDatasetCenter=false&startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3912W12324_N3955W12324_N3955W12251_N3912W12251&colorscale=velocity&autoColorScale=false&minScale=-10&maxScale=10&background=satellite&refPointLat=39.33624&refPointLon=-122.87685) | [![](images/insarmaps/mendocino_north_vvfine.jpg)](http://149.165.153.50/start/39.7333/-122.8768/10.3?flyToDatasetCenter=false&startDataset=NISAR_desc_143_dolphin_13-13_1-1_20251027-XXXXXXXX_N3955W12324_N3992W12324_N3992W12251_N3955W12251&colorscale=velocity&autoColorScale=false&minScale=-10&maxScale=10&background=satellite&refPointLat=39.73193&refPointLon=-122.87657) |

# Back up results

## NISAR MintPy (GUNW): A135 F21 and D143 F69

The whole frames that serve as stacks for the Mendocino runs, from the GUNWs with MintPy (160 m pixels, ERA5 troposphere, linear deramp), with the ionosphere screens of the GUNWs subtracted and the late October pair repaired. Same view, color scale (-10 to +10 cm/yr) and reference point, made by `scripts/make_images_nisar_mintpy.bash`.

| A135 F21, 2025-11-19 to 2026-12-08 (32 dates) | D143 F69, 2025-10-27 to 2026-12-09 (30 dates) |
|---|---|
| [![](images/insarmaps/ncalif_mintpy_a135.jpg)](http://149.165.153.50/start/38.6500/-122.4500/7.6?flyToDatasetCenter=false&startDataset=NISAR_asc_135_mintpy_2-2_20251119-20261208&colorscale=velocity&autoColorScale=false&minScale=-10&maxScale=10&background=satellite&refPointLat=38.88763&refPointLon=-122.66355) | [![](images/insarmaps/ncalif_mintpy_d143.jpg)](http://149.165.153.50/start/38.6500/-122.4500/7.6?flyToDatasetCenter=false&startDataset=NISAR_desc_143_mintpy_2-2_20251027-20261209&colorscale=velocity&autoColorScale=false&minScale=-10&maxScale=10&background=satellite&refPointLat=38.88763&refPointLon=-122.66355) |

Effect of the ionosphere correction, as the standard deviation between consecutive dates after removing a plane:

| Frame | Median step, off (mm) | On (mm) | Steps improved | Late October step, off (mm) | Not repaired (mm) | Repaired (mm) |
|---|---|---|---|---|---|---|
| A135 F21 | 19.5 | 16.9 | 26 of 31 | 13.6 | 54.2 | 13.2 |
| D143 F69 | 30.7 | 20.0 | 27 of 29 | 24.6 | 53.3 | 22.6 |

The commands differ in the template; the ionosphere options are `mintpy.ionosphericDelay.method = split_spectrum` and `mintpy.ionosphericDelay.repairDate12` (20261021_20261102 for A135, 20261010_20261022 for D143).

```
minsarIsce3App.bash $TE/NorthCalifF21NisarA135.template --dostep mintpy
minsarIsce3App.bash $TE/NorthCalifF69NisarD143.template --dostep mintpy
```

## ALOS-2 MintPy: tracks 169 and 170

Full stripmap frame 2800 of both descending tracks, processed with the ISCE2 alosStack (ionosphere correction on), 70 (azimuth) x 12 (range) looks, MintPy with ERA5 troposphere correction and quadratic deramp. Track 169: 2015-02-25 to 2025-05-07 (160 dates); track 170: 2015-02-16 to 2025-04-28 (114 dates). Both images use the same view and the same color scale (-5 to +5 cm/yr), made by `scripts/make_images_alos2.bash`. These stacks are the source of the site runs (`--stack`).

| ALOS-2 D169 MintPy | ALOS-2 D170 MintPy |
|---|---|
| [![](images/insarmaps/ncalif_mintpy_d169.jpg)](http://149.165.153.50/start/40.5500/-122.9000/7.0?flyToDatasetCenter=false&startDataset=ALOS2_desc_169_mintpy_70-12_20150225-20250507_N4240W12414_N4240W12022_N3881W12022_N3881W12414&autoColorScale=false&minScale=-5&maxScale=5) | [![](images/insarmaps/ncalif_mintpy_d170.jpg)](http://149.165.153.50/start/40.5500/-122.9000/7.0?flyToDatasetCenter=false&startDataset=ALOS2_desc_170_mintpy_70-12_20150216-20250428_N4240W12588_N4240W12103_N3868W12103_N3868W12588&autoColorScale=false&minScale=-5&maxScale=5) |

## Detailed conclusions

- **ALOS-2 D169:** both landslides stand out in the 10-year velocity (Boulder Creek: the elongated feature in the centre and a smaller one to the south, below -5 cm/yr; Graham: several patches on the west side and in the south). The rest of the scene is flat; this is the reference for the NISAR runs.
- **NISAR 2025 (before the gap):** 3 and 4 dates over 1.5 to 2.4 months. The velocity is extrapolated to cm/yr from two or three interferograms (2nd to 98th percentile of -17 to +22 cm/yr at Boulder Creek, -43 to +27 at Graham) and the images are speckled noise with many masked pixels. Not usable for the landslides.
- **NISAR A135 2026:** the Boulder Creek landslide appears with the same shape and sign as in ALOS-2 (below -5 cm/yr), as do the small features to the north-west and south-east. A regional gradient of several cm/yr runs across the scene (positive in the west, negative in the north-east) and is of the same size as the landslide signal at the edges of the color scale. Graham shows some of the ALOS-2 patches (centre-left and south-east) but the gradient is stronger than the signal.
- **NISAR D71 2026:** the Boulder Creek landslide appears with the opposite sign to ALOS-2 (above +5 cm/yr, while ALOS-2 D169 has the same look direction and shows below -5), and there is a strong north-west to south-east gradient. At Graham an east-west gradient of more than 10 cm/yr (west above +5, east below -5) covers the whole AOI and the landslide patches are not visible. This is the least reliable run.
- **Gradients in the NISAR 2026 series:** they are of large scale (several km) and 6 months long, so they are residual atmosphere, ionosphere or orbit errors, not deformation. The runs use OPERA troposphere and GUNW ionosphere corrections and no ramp removal; the ALOS-2 runs apply a linear deramp. The ramp setting for NISAR has not been tested.
- **ALOS-2 MintPy D169 and D170:** at 70x12 looks most of both frames is within ±1-2 cm/yr. D169 has a gradient to above +5 and then below -5 cm/yr in the north-east corner, at the frame edge, which is more likely residual ionosphere or troposphere than deformation. Both tracks show patches below -5 cm/yr in the south-east, at the same place, probably subsidence in the Sacramento Valley. D170 has a broad +2 to +4 cm/yr band in the north. The landslides are too small to show at this scale; the frames serve as stacks and as a check of the large-scale signal.
- **NISAR MintPy A135 F21 and D143 F69:** the ionosphere correction lowers the scatter between dates on both frames, and the repair of the late October screen, estimated on Appalachia frames, also works here. The A135 velocity hardly gains: it correlates by 0.93 with the uncorrected run and its spread is the same (5.0 against 4.9 cm/yr). Both frames show strongly negative, noisy velocities in the Sacramento Valley. D143 has gradients of more than 10 cm/yr across the frame and a strip of strongly negative values along its eastern edge, an artifact. The San Francisco Peninsula is offset with opposite signs on the two tracks; whether by unwrapping across the bay or by plate motion was not examined.
- **Mendocino National Forest NISAR D143:** the zoom-ins at ±25 cm/yr show sharply bounded landslides on a flat background. Displacement over the 13 months at a point picked on each slide: Black Butte +21 cm (a step of 20 cm between January and March 2026, flat afterwards), Plaskett -42 cm (nearly linear, the largest signal, an elongated body of about 500 m), Sheet Iron -22 cm with a partial rebound to -13 cm after September 2026, Sheet Iron 2 -12 cm with a rebound to -4 cm, and Lake Pillsbury -18 cm (two bodies, slowing down after July). The Blue Slides are two elongated positive bodies above +25 cm/yr; no series was read from them. Opposite signs (Black Butte and Blue Slides positive, the others negative) fit slopes facing different directions seen from one look direction; this needs to be checked against slope aspect and the mapped landslides. In the overview (±10 cm/yr) South is positive almost everywhere (the median of the fitted velocities is -0.7 cm/yr, so the level is not reliable) and North is negative in the centre and positive in the west and east, gradients of more than 10 cm/yr that hide the slides; the reference point marker of these views does not sit at the intended point and needs to be checked. North has 78% valid pixels against 98% in South. No ALOS-2 run covers these AOIs for comparison.
- **Mendocino National Forest, ascending:** the look directions of A135 and D143 separate vertical from east-west motion, which would settle the opposite signs of the slides seen by D143 alone. The South can be done now over nearly the whole D143 period, at 15 m; the D143 run has to be brought to the same pixel size, with its October pair repaired. In the North, the step of Black Butte (January to March 2026) falls into the gap of A135 F22, so only the split-spectrum series could show it.
- **Open questions:** whether the D71 sign flip at Boulder Creek is a real difference between the 6-month and 10-year motion (the landslide may have reversed or accelerated), a sign convention in the NISAR product conversion, or a reference-point effect; whether a linear deramp removes the gradients; whether the GUNW ionosphere helps or adds noise for such short series (a rerun with `--iono-method no` would show); and what the ASF reprocessing (the planned fill of 2026-01 to 2026-06) will add. ALOS-2 track 170 commands exist in `slides1.bash` but were not run.
