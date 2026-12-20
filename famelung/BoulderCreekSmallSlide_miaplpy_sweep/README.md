# Boulder Creek slide: MiaplPy ministack size and window sweep (ALOS-2 D169)

## Summary

MiaplPy was run on a small Boulder Creek AOI (ALOS-2 descending track 169, 148 dates, 2015-2025) with ministacks of 10, 20 and 30 images and a 25 (azimuth) x 7 (range) window. The ministack size changes almost nothing: the landslide looks the same in all three runs, velocities differ by about 0.5 cm/yr RMS, and run time is the same.

## Conclusion

Larger ministacks did not improve the result for this AOI: they kept slightly fewer pixels (9.2-9.4% vs 9.8% of land), found fewer pixels faster than 3 cm/yr (about 7500 vs 9600) and left larger time-series residuals (38-42 mm vs 33 mm). Ministack 10, the default, is the best of the three here. The 51 x 9 runs follow in the same report.

## Runs

| Run | Ministack | Window (azimuth x range) | Min. temporal coherence | Directory |
|---|---|---|---|---|
| 10-25-7 | 10 | 25 x 7 | 0.55 | `miaplpy_10-25-7_201502-202505` |
| 20-25-7 | 20 | 25 x 7 | 0.55 | `miaplpy_20-25-7_201502-202505` |
| 30-25-7 | 30 | 25 x 7 | 0.55 | `miaplpy_30-25-7_201502-202505` |

- **Data:** ALOS-2 stripmap frame 2800, descending track 169, stack of `NCalif2800Alos2D169`, 148 dates (2015-02-25 to 2025-05-07).
- **AOI:** 40.00:40.10,-123.52:-123.40 (about 11 x 10 km), project `BoulderCreekSmallSlideAlos2D169`.
- **MiaplPy:** sequential EMI phase linking, Delaunay network with 4 connections, whirlwind unwrapping, linear deramp. Config of 10-25-7 in `configs/`.
- **Node:** one pvc node (96 cores, 1 TB), runs one after the other.

## Commands

The runs differ only in `--miaplpy.inversion.ministackSize`.

```
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 25 --range-window 7 --miaplpy.inversion.ministackSize 10 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 25 --range-window 7 --miaplpy.inversion.ministackSize 20 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
minsarApp.bash 40.00:40.10,-123.52:-123.40 BoulderCreekSmallSlide --platform Alos2 --flight-dir desc --asf.relativeOrbit 169 --start miaplpy --stack NCalif2800Alos2D169 --azimuth-window 25 --range-window 7 --miaplpy.inversion.ministackSize 30 --miaplpy.timeseries.minTempCoh 0.55 --mintpy.networkInversion.minTempCoh 0.55
```

## Velocity maps

Same view, -5 to +5 cm/yr line-of-sight velocity, same reference point (40.04187, -123.50831), made by `scripts/make_images.bash`.

| Ministack 10 | Ministack 20 | Ministack 30 |
|---|---|---|
| [![](images/insarmaps/10-25-7.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_10-25-7_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) | [![](images/insarmaps/20-25-7.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_20-25-7_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) | [![](images/insarmaps/30-25-7.jpg)](http://149.165.153.50/start/40.0500/-123.4600/12.9?startDataset=ALOS2_desc_169_miaplpy_30-25-7_20150225-20250507_N4012W12355_N4012W12338_N3999W12338_N3999W12355&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-5&maxScale=5&refPointLat=40.04187&refPointLon=-123.50831&background=satellite) |

## Statistics

From the geocoded HE5 of each run (`scripts/sweep_stats.py`). Velocities are relative to the common reference point; differences are to ministack 10, on the pixels both runs keep. Pixels kept are those above the minimum temporal coherence, as a share of land pixels; residual is the standard deviation of each time series around its linear fit.

| Run | Pixels kept | Mean temp. coh. | Temp. coh. > 0.7 | Velocity cm/yr p2 / p50 / p98 | Pixels < -3 cm/yr | Residual mm (median) | RMS diff to 10-25-7 cm/yr | Phase linking | Whole run |
|---|---|---|---|---|---|---|---|---|---|
| 10-25-7 | 9.8% | 0.36 | 3.5% | -2.7 / -1.0 / 0.3 | 9587 | 33.4 | - | 24 min | 1 h 27 min |
| 20-25-7 | 9.2% | 0.35 | 3.5% | -2.6 / -0.9 / 0.3 | 7504 | 37.9 | 0.53 | 23 min | 1 h 25 min |
| 30-25-7 | 9.4% | 0.34 | 3.5% | -2.6 / -0.9 / 0.3 | 7467 | 42.0 | 0.56 | 24 min | 1 h 28 min |

## Detailed conclusions

- **Landslide:** the slide is a sharp band of -5 cm/yr or faster in all three runs, with the same outline and the same two smaller patches to the south. Ministack 10 shows the band slightly more densely.
- **Ministack size:** going from 10 to 20 or 30 lowers the share of kept pixels a little and raises the residuals by 13-26%; the velocity field itself changes by about 0.5 cm/yr RMS. With 148 dates and L-band coherence the longer pairs inside a larger ministack do not help here.
- **Cost:** phase linking took 23-24 min for every ministack size, so cost is no reason to choose either.
- **Reference point:** MintPy chose a different reference point in each run (40.0088/-123.4047, 40.0591/-123.4637, 40.0291/-123.4116), each with a temporal coherence of only 0.21-0.27 and outside the coherence mask. Referenced to those points, 20-25-7 showed a 2.4 cm/yr offset and twice the residuals of 10-25-7. All numbers and images here use one common point instead, a block with temporal coherence of at least 0.95 in every run. Why MintPy picks such low-coherence points needs a look.
- **Open:** the 51 x 9 window (ministacks 20 and 30, with minimum temporal coherence 0.45) and the 77 x 11 window follow.
