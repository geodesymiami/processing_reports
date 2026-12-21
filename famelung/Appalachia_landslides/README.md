# Appalachia landslides: Hot Springs area, NISAR A47 at 5 m (vvfine)

## Summary

Two areas near Hot Springs (Tennessee–North Carolina border) were processed at 5 m pixels (`--resolution vvfine`) as `--stack` children of the whole-frame run of NISAR ascending track 47, frame 20, with the ionosphere correction of that frame. Two possible slides stand out, Jones Meadow (NC) and Del Rio (TN); elsewhere the velocities of ±10 cm/yr over 10 months follow slope direction rather than landslide shapes.

## Conclusion

Jones Meadow (about +10 cm/yr next to -5 cm/yr within 150 m) and Del Rio (about -10 cm/yr over a 350 m wide slope) are candidates, not confirmed slides. Across both areas the velocity changes sign between opposite valley sides (correlation with the east-west slope -0.32 and -0.35), and the two runs reproduce the same pattern where they overlap (correlation 0.68). Whether this is downslope creep or an artifact of the geometry or the DEM is open; the series has 24 dates in 10 months and no second track yet.

## Possible slides

Each image is the insarmaps view in which the site was picked, with a profile (velocity and topography) and, for Jones Meadow, the time series of the selected point. Color scale -10 to +10 cm/yr line-of-sight velocity, positive toward the satellite.

| Jones Meadow, NC (Hot Springs East) | Del Rio, TN (Hot Springs West) |
|---|---|
| [![](images/insarmaps/slide_jonesmeadow.jpg)](http://149.165.153.50/start/36.0236/-82.7002/16.6209?startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3588W08300_N3611W08300_N3611W08264_N3588W08264&flyToDatasetCenter=false&pointLat=36.02405&pointLon=-82.70198&colorscale=velocity&pixelSize=10&background=satellite&contours=true&minScale=-10&maxScale=10&profile=36.02332%2C-82.70338%2C36.02466%2C-82.70022) | [![](images/insarmaps/slide_delrio.jpg)](http://149.165.153.50/start/35.9189/-82.9800/15.4889?startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3589W08317_N3598W08317_N3598W08291_N3589W08291&flyToDatasetCenter=false&pointLat=35.93283&pointLon=-82.96168&colorscale=velocity&background=satellite&contours=true&minScale=-10&maxScale=10&profile=35.92043%2C-82.98905%2C35.92059%2C-82.97946) |

- **Jones Meadow, NC** (36.024 N, 82.702 W, about 1150 m elevation): a red area of about 150 m next to a blue one, on the slope below the 1250 m contour. Along the 320 m profile the velocity steps from about -5 to +8 cm/yr. The selected point moves 9 cm toward the satellite in 10 months (102 mm/yr, temporal coherence 0.64, phase similarity 0.88), mostly from 2026-05 on.
- **Del Rio, TN** (35.920 N, 82.980 W, 400-550 m elevation, west of the French Broad River): an elongated area of -10 cm/yr and less, about 350 m wide along the 860 m profile, on a slope that rises to the east and so faces away from the satellite.

## Hot Springs West and East

Same color scale, satellite background and contours; each run keeps its own reference point. Made by `scripts/make_images.bash`.

| Hot Springs West, 2025-12-19 to 2026-10-15 (24 dates) | Hot Springs East, 2025-12-19 to 2026-10-15 (24 dates) |
|---|---|
| [![](images/insarmaps/hotsprings_west.jpg)](http://149.165.153.50/start/35.9350/-83.0381/12.0?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3589W08317_N3598W08317_N3598W08291_N3589W08291&colorscale=velocity&minScale=-10&maxScale=10&contours=true&background=satellite) | [![](images/insarmaps/hotsprings_east.jpg)](http://149.165.153.50/start/35.9950/-82.8154/11.4?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15-13-13-1-1_20251219-20261015_N3588W08300_N3611W08300_N3611W08264_N3588W08264&colorscale=velocity&minScale=-10&maxScale=10&contours=true&background=satellite) |

## Frame used as stack

`AppalachiaF20NisarA47`, all 32 dates (2025-11-01 to 2026-12-14), 100 m pixels, same color scale. Its ionosphere correction is the one the Hot Springs runs use. The bands of more than ±10 cm/yr across the frame are not deformation; the run with 24 dates (2025-12-19 to 2026-10-15) is [here](http://149.165.153.50/start/36.6204/-84.3444/7.4?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15_25-25_20-20_20251219-20261015_N3510W08623_N3814W08623_N3814W08246_N3510W08246&colorscale=velocity&minScale=-10&maxScale=10&background=satellite).

[![](images/insarmaps/frame_a47.jpg)](http://149.165.153.50/start/36.6120/-84.3412/7.0?flyToDatasetCenter=false&startDataset=NISAR_asc_047_dolphin_15_25-25_20-20_20251101-XXXXXXXX_N3509W08623_N3814W08623_N3814W08245_N3509W08245&colorscale=velocity&minScale=-10&maxScale=10&background=satellite)

## Runs

| Area | AOI | Project | Pixels | Valid | Run time (wrapped, unwrap, timeseries, he5) |
|---|---|---|---|---|---|
| Hot Springs West | 35.89:35.98,-83.166:-82.91 | HotSpringsWestNisarA47 | 2191 x 4705 | 84% | 35 min, 6 min, 2 min, 3 min |
| Hot Springs East | 35.89:36.1,-82.99:-82.64 | HotSpringsEastNisarA47 | 4896 x 6487 | 73% | 1 h 42 min, 16 min, 7 min, 6 min |

- **Data:** NISAR GSLC frequency A, ascending track 47, frame 20, linked from the whole-frame project `AppalachiaF20NisarA47` (no own download).
- **Dolphin:** half-window 6x6 (window 13x13), strides 1x1, ministack 15, 5 m pixels, OPERA troposphere correction, linear deramp.
- **Dates:** 24 dates, 2025-12-19 to 2026-10-15. Dolphin ran on all 32 dates of the frame (2025-11-01 to 2026-12-14); the HDF-EOS5 files keep the 24 dates inside `--start-date 20251214 --end-date 20261016`, which leaves out the first dates, where the frame's ionosphere correction changes most (up to 0.7 m between two dates).
- **Ionosphere:** GUNW correction of the whole frame (`AppalachiaF20NisarA47/dolphin_coarse_ms15_all/iono_gunw`, 100 m pixels, reference 2025-11-01), warped onto the 5 m grid of each child.
- **Coverage:** both images have no data south of a diagonal line (about 35.92 N in the east to 35.89 N in the west); the cause is not checked. The frame run has a similar unexplained limit: its valid area is only a strip of frame 20.

## Commands

The two areas differ in the AOI; the second command of each area redoes only the HDF-EOS5 step with the date window.

```
minsarIsce3App.bash AppalachiaF20 --flight-dir asc --platform NISAR --asf.relativeOrbit 47 --asf.frame 20 --whole-frame --resolution coarse
minsarIsce3App.bash 35.89:35.98,-83.166:-82.91 HotSpringsWest --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine
minsarIsce3App.bash 35.89:35.98,-83.166:-82.91 HotSpringsWest --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine --start dolphin_2_he5 --start-date 20251214 --end-date 20261016
minsarIsce3App.bash 35.89:36.1,-82.99:-82.64 HotSpringsEast --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine --start dolphin_wrapped
minsarIsce3App.bash 35.89:36.1,-82.99:-82.64 HotSpringsEast --flight-dir asc --platform NISAR --stack AppalachiaF20NisarA47 --resolution vvfine --start dolphin_2_he5 --start-date 20251214 --end-date 20261016
```

## Velocity statistics

Linear fit of the displacement time series over all valid pixels, LOS velocity in cm/yr, and its correlation with the DEM height and slope.

| Run | 2nd percentile | Median | 98th percentile | Corr. with height | Corr. with east-west slope | Corr. with north-south slope |
|---|---|---|---|---|---|---|
| Hot Springs West | -9.9 | -1.7 | 4.0 | 0.06 | -0.32 | 0.02 |
| Hot Springs East | -9.7 | -1.7 | 4.6 | 0.08 | -0.35 | -0.01 |

Overlap of the two runs (35.89 to 35.98 N, 82.99 to 82.91 W, 155,000 sample points): correlation 0.68, median difference -2.0 cm/yr (different reference points), standard deviation of the difference 3.9 cm/yr against 5.3 (West) and 3.8 (East) cm/yr.

## Detailed conclusions

- **Possible slides:** both sites are on slopes and stand out from their surroundings, Jones Meadow by its sharp red-blue step, Del Rio by its size and uniform -10 cm/yr. Del Rio faces away from the satellite, like the slopes with the general negative bias, so it needs the same check against a DEM or geometry artifact; Jones Meadow's time series rises steadily from 2026-05 on, whereas a DEM error would follow each date's perpendicular baseline. Field or optical evidence is needed for either.
- **Frame:** at frame scale the velocity is dominated by bands of more than ±10 cm/yr, the ionosphere problem of the early dates; the Hot Springs runs subtract this run's correction, so part of their broad patterns may come from it.
- **Hot Springs West:** the map is a mosaic of blue and yellow-red patches a few hundred meters across that follow the valley sides along the French Broad River; the river itself and the flat valley floor are near zero. A few compact red spots sit on steep slopes (e.g. at the north-west corner), but they are no stronger than the slope pattern around them.
- **Hot Springs East:** the same slope pattern in the south (the Unaka Mountains), plus broader areas of -5 to -10 cm/yr in the north-east and centre that do not follow single slopes. These broad areas are larger than a landslide and look like residual atmosphere or ionosphere.
- **Comparison:** the two runs share the slope pattern in their overlap (correlation 0.68), so it is in the data and not noise of one phase linking. The velocity does not depend on height (correlation below 0.1), which rules out a height-dependent troposphere, but it depends on the east-west slope: slopes rising to the east have lower values. NISAR looks left, so on this ascending track it looks west from the east; these slopes face away from the satellite.
- **Open questions:**
  - Downslope creep or artifact? Downslope motion on a slope facing away from the satellite (west and down) is away from it, as seen, and on slopes facing it the horizontal part is toward it; but a DEM or geolocation error would also give opposite signs on opposite slopes. The HDF-EOS5 files carry no perpendicular baseline (0), so a DEM error cannot be fitted. A descending track (or a longer series) would separate the two.
  - The ionosphere correction comes from a 100 m frame run whose early dates jump by up to 0.7 m; the date window removes those dates from the files, but the correction is still referenced to 2025-11-01.
  - Why both runs and the frame run have no data on parts of their area (the diagonal southern edge here, the strip of the frame run).
