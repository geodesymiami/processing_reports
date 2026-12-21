# Boulder Creek slide: effect of the MiaplPy ministack size (ALOS-2 D169)

## Summary

MiaplPy was run on a small Boulder Creek AOI (ALOS-2 descending track 169, 148 dates, 2015-2025) with ministacks of 10, 20 and 30 images, at three window sizes. A longer ministack gave no better result: at both windows where sizes could be compared it kept slightly fewer pixels, found fewer fast-moving pixels and left larger residuals, and it did not change the run time. The window size, not the ministack size, sets the cost of phase linking.

## Conclusion

For this AOI the default ministack of 10 is the best choice. Ministacks of 20 and 30 changed the velocity field by only 0.4-0.6 cm/yr RMS, against a landslide signal faster than 5 cm/yr, so the slide looks the same, but the trend in pixel yield and residuals points the same way at both windows. Phase linking takes 23-24 min at 25 x 7, 48-51 min at 51 x 9 and 85 min at 77 x 11, whatever the ministack; unwrapping takes about 1 min in every run, and the other steps 12-15 min.

## Runs

| Run | Ministack | Window (azimuth x range) | Min. temporal coherence | Tropospheric correction | Directory |
|---|---|---|---|---|---|
| 10-25-7 | 10 | 25 x 7 | 0.55 | ERA5 | `miaplpy_10-25-7_201502-202505` |
| 20-25-7 | 20 | 25 x 7 | 0.55 | ERA5 | `miaplpy_20-25-7_201502-202505` |
| 30-25-7 | 30 | 25 x 7 | 0.55 | ERA5 | `miaplpy_30-25-7_201502-202505` |
| 20-51-9 | 20 | 51 x 9 | 0.45 | ERA5 | `miaplpy_20-51-9_201502-202505` |
| 30-51-9 | 30 | 51 x 9 | 0.45 | ERA5 | `miaplpy_30-51-9_201502-202505` |
| 30-77-11 | 30 | 77 x 11 | 0.45 | none | `miaplpy_30-77-11_201502-202505` |

- **Data:** ALOS-2 stripmap frame 2800, descending track 169, stack of `NCalif2800Alos2D169`, 148 dates (2015-02-25 to 2025-05-07).
- **AOI:** 40.00:40.10,-123.52:-123.40 (about 11 x 10 km), project `BoulderCreekSmallSlideAlos2D169`.
- **MiaplPy:** sequential EMI phase linking, Delaunay network with 4 connections, whirlwind unwrapping, linear deramp. Config of 10-25-7 in `configs/`.
- **Node:** one pvc node (96 cores, 1 TB), runs one after the other.
- **Comparable runs:** ministack sizes can only be compared at the same window and the same minimum temporal coherence: at 25 x 7 (sizes 10, 20, 30) and at 51 x 9 (sizes 20, 30). Runs at different windows are not comparable, because the minimum temporal coherence differs (0.55 vs 0.45). 77 x 11 has a single run.

## Commands

The runs differ in `--miaplpy.inversion.ministackSize`, the window and the minimum temporal coherence; 30-77-11 also has no tropospheric correction.

```
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 25 --range-window 7 --miaplpy.inversion.ministackSize 10 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 25 --range-window 7 --miaplpy.inversion.ministackSize 20 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 25 --range-window 7 --miaplpy.inversion.ministackSize 30 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 51 --range-window 9 --miaplpy.inversion.ministackSize 20 --miaplpy.timeseries.minTempCoh 0.45 --mintpy.networkInversion.minTempCoh 0.45
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 51 --range-window 9 --miaplpy.inversion.ministackSize 30 --miaplpy.timeseries.minTempCoh 0.45 --mintpy.networkInversion.minTempCoh 0.45
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 77 --range-window 11 --miaplpy.inversion.ministackSize 30 --miaplpy.timeseries.minTempCoh 0.45 --mintpy.networkInversion.minTempCoh 0.45 --mintpy.troposphericDelay.method no
```

## Velocity maps

Same view, -5 to +5 cm/yr line-of-sight velocity, same reference point (40.04187, -123.50831, temporal coherence 0.95 in every run), made by `scripts/make_images.bash`. Rows are windows, columns ministack sizes.

| Window | Ministack 10 | Ministack 20 | Ministack 30 |
|---|---|---|---|
| 25 x 7 | [![](images/insarmaps/10-25-7.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_10-25-7_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) | [![](images/insarmaps/20-25-7.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_20-25-7_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) | [![](images/insarmaps/30-25-7.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_30-25-7_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) |
| 51 x 9 | not run | [![](images/insarmaps/20-51-9.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_20-51-9_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) | [![](images/insarmaps/30-51-9.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_30-51-9_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) |
| 77 x 11 | not run | not run | [![](images/insarmaps/30-77-11.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_30-77-11_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) |

## Statistics

From the geocoded HE5 of each run (`scripts/sweep_stats.py`). Pixels kept are those above the minimum temporal coherence, as a share of land pixels; residual is the standard deviation of each time series around its linear fit; velocities are relative to the common reference point. Compare rows only within a window (same minimum temporal coherence).

| Run | Pixels kept | Mean temp. coh. | Temp. coh. > 0.7 | Velocity cm/yr p2 / p50 / p98 | Pixels < -3 cm/yr | Residual mm (median) |
|---|---|---|---|---|---|---|
| 10-25-7 | 9.8% | 0.36 | 3.5% | -2.7 / -1.0 / 0.3 | 9587 | 33.4 |
| 20-25-7 | 9.2% | 0.35 | 3.5% | -2.6 / -0.9 / 0.3 | 7504 | 37.9 |
| 30-25-7 | 9.4% | 0.34 | 3.5% | -2.6 / -0.9 / 0.3 | 7467 | 42.0 |
| 20-51-9 | 30.0% | 0.40 | 4.7% | -2.3 / -1.0 / -0.1 | 17791 | 38.5 |
| 30-51-9 | 28.1% | 0.39 | 4.6% | -2.1 / -0.8 / 0.2 | 12219 | 40.4 |
| 30-77-11 | 38.4% | 0.43 | 6.1% | -1.9 / -0.8 / 0.1 | 11429 | 40.3 |

RMS difference of the velocity between ministack sizes, on the pixels both runs keep:

| Window | 10 vs 20 | 10 vs 30 | 20 vs 30 |
|---|---|---|---|
| 25 x 7 | 0.53 cm/yr | 0.56 cm/yr | 0.50 cm/yr |
| 51 x 9 | - | - | 0.41 cm/yr |

## Timing

Wall time of each MiaplPy step on the pvc node, from the `node_log` of each step, in minutes. Phase linking is split into parts that run in parallel.

| Run | Phase linking | Unwrapping | Other steps 1, 3, 4, 6, 7, 8 | Time-series correction | Steps 1-9 |
|---|---|---|---|---|---|
| 10-25-7 | 24 | 1 | 12.5 | 31.5 | 71 |
| 20-25-7 | 22.5 | 1 | 13 | 32 | 71 |
| 30-25-7 | 24 | 1 | 12.5 | 32 | 73 |
| 20-51-9 | 48 | 1 | 12.5 | about 35 | cut off at the HE5 by a job cancellation |
| 30-51-9 | 51 | 1 | 12.5 | 33 | 100 |
| 30-77-11 | 85 | 1 | 15 | 24.5 | 128 |

- **Phase linking** is the only step whose time depends on the settings, and it depends on the window: 23-24 min at 25 x 7, 48-51 min at 51 x 9, 85 min at 77 x 11. The ministack size changes it by 6-7%.
- **Unwrapping** took about 1 min in every run.
- **Other steps** (load data, concatenate patches, interferograms, load interferograms, interferogram correction, network inversion) took 12-15 min in every run.
- **Time-series correction** takes 32-33 min with the ERA5 correction (about 8 min of it is the ERA5 delay) and 24.5 min without.

## Detailed conclusions

- **Ministack size:** at 25 x 7, ministacks of 20 and 30 kept 9.2-9.4% of land against 9.8% for 10, found 22% fewer pixels faster than 3 cm/yr (7500 vs 9600) and had 13-26% larger residuals (38-42 mm vs 33 mm). At 51 x 9, 30 against 20 shows the same direction: 28.1% against 30.0% pixels kept, 31% fewer fast pixels (12200 vs 17800), residual 5% larger (40.4 vs 38.5 mm). The differences are small and come from one AOI; no significance test was made.
- **What we would expect:** a longer ministack gives each phase-linking estimate more images, which helps where the scatterers stay stable, while a shorter one follows changes of the scattering (vegetation, seasons) and keeps a disturbed period local. With L-band coherence a small difference was expected, and the measured one favours the shorter ministack. This area is vegetated, which could explain why more images per ministack do not help; the report did not test that.
- **Landslide:** the slide is a sharp band of -5 cm/yr or faster with the same outline, and the same two smaller patches to the south, in all six runs. The velocity field changes by 0.4-0.6 cm/yr RMS between ministack sizes, a tenth of the signal.
- **Window:** the 51 x 9 runs keep three times as many pixels as the 25 x 7 runs and 77 x 11 more still, but this is mixed with the lower minimum temporal coherence (0.45 vs 0.55), so the windows cannot be ranked from these runs. The time cost is clear: 2x for 51 x 9 and 3.5x for 77 x 11 in phase linking.
- **Cost:** neither ministack size nor unwrapping matters for the run time; the window does. At 77 x 11 phase linking alone is two thirds of the run.
- **Reference point:** MintPy chose reference points with a temporal coherence of only 0.21-0.27 in the first three runs. All numbers and images here use one common point instead, with temporal coherence 0.95 in every run. Why MintPy picks such points needs a look.
- **Not tested:** ministack 5 or smaller, one ministack for all 148 dates, 77 x 11 with ministacks 10 and 20, the same minimum temporal coherence at all windows, and a run without the ERA5 correction at the smaller windows. 30-77-11 has no tropospheric correction, so its residual cannot be compared with the others.
