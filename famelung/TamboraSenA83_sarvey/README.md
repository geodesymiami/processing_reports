# SARvey parameter tests — TamboraSenA83 (Sentinel-1 ascending track 83)

Date: 2026-12-12. Status: 23 of 23 runs finished and ingested; all done.

## Assessment

**Which settings to use.** The quality of a SARvey result depends mainly on the density of the first-order network. Sparse first-order sets (`grid_size` 200 m, `coherence_p1` 0.9, DS mask at 0.8) fail on both areas: they leave weakly connected clusters that unwrap with block offsets of 5–35 mm/yr, which appear right after the long 2022–2023 acquisition gaps. Once the network is dense, the network type, `num_ifgs`, PS against DS and the step 3–4 options change velocities by only 1–2 mm/yr. The choice is then about coverage, noise and time.

- **Default (any area size):** PS first-order points with `grid_size: 0`, `coherence_p1: 0.8`, `sb` network with `num_ifgs: 3`, then steps 3–4 with `use_phase_linking_results: true`, `coherence_p2: 0.7` and `apply_aps_filtering: true` (`ps_sb3_c80_g0_p2c70pl_aps`). It gives the most points (54,000 small, 209,000 large) at 6–7 mm noise, agrees with the steps 1–2 result to about 1 mm/yr, and runs in 14 min (small) and 64 min (large).
- **Steps 1–2 only, PS (quick look):** `ps_sb3_c80_g0_p1`. On large areas `star` is a third faster with the same velocities but noisier time series.
- **Steps 1–2 only, DS:** `ds_sb3_c50_g0_mpl70s20_p1`, on the SLC stack rebuilt from the phase-linked amplitude and phase, with a mask of phase-linking coherence ≥ 0.7 and more than 20 siblings. On that stack SARvey's coherence and consistency check do not filter quality, so the mask must. A mask at 0.8 is too sparse and misses the fastest pixels.
- **Large areas:** use the default. Step 1 dominates the run time and grows faster than the area (6 → 33 min for PS c80, 11 → 85 min for DS mpl70). Adding pixels in steps 3–4 with phase linking is cheaper than a denser first-order set (`coherence_p1` 0.7 or DS first-order points), and it keeps unwrapping errors local, because second-order points are unwrapped against nearby first-order points.
- **Not needed:** `num_ifgs: 5`, `coherence_p1: 0.7`, DS first-order runs as input for steps 3–4.

Agreement between runs shows consistency, not accuracy. The sharp velocity boundaries on the caldera walls and the NE flank on the large area (−0.5 to −1.2 cm/yr depending on the run) are open until compared with the descending track and MiaplPy.

| Setting | Recommended | Accuracy | Time |
|---|---|---|---|
| `consistency_check.grid_size` | 0 | 200 m (default) leaves 46 points on small: long arcs, no agreement with any other run. 0 keeps every pixel above the threshold. | 200 m: 1 min, but unusable |
| `consistency_check.coherence_p1` | 0.8 | 0.9 is sparse: block offsets of 16 mm/yr in the west, with jumps of 37–47 mm (more than half a wavelength) after the 2022–2023 gaps, a spatial unwrapping error. 0.8 rejects 4% of candidates. 0.7 doubles the points and agrees with 0.8 to 1.1 mm/yr, but rejects 27% (more marginal arcs). | 0.9: 2 / 7 min. 0.8: 6 / 33 min. 0.7: 24 min on small, 4 times 0.8 |
| `preparation.ifg_network_type` | `sb` | `star` gives the same velocities (0.8–1.9 mm/yr std), noisier steps 1–2 time series (12.4 against 8.8 mm on small) and 20% fewer candidates. Its long temporal baselines across the gaps caused no visible errors. | `star`: a third faster, 232 against 682 interferograms, a third of the disk |
| `preparation.num_ifgs` | 3 | 5 changed nothing with a dense first-order set; it would matter only for a sparse one across the gaps. | 5: about 10% slower |
| DS first-order points (rebuilt phase-linked stack, mask) | not needed; for steps 1–2 only, mask 0.7 | Mask 0.8 is sparse: block offsets, misses the fast pixels (5th percentile −9 against −27 mm/yr). Mask 0.7 is dense and low noise, but the consistency check removes under 1.5% and no longer filters quality. NE flank on large differs from PS by about 0.7 cm/yr. Mask 0.6 doubles the points of 0.7 and agrees with it to 1.3 mm/yr (small only). | mask 0.7: 11 / 85 min, the slowest large run |
| Steps 3–4 | run them | Second-order points are unwrapped against nearby first-order points, so bad ones do not spread through the network; densification drops 1–2% (4–5% on large). Velocities agree with steps 1–2 to 0.4–1.3 mm/yr. | +2–8 min small, +14–31 min large |
| `phase_linking.use_phase_linking_results` | true | 2–5 times the points (small 11,507 → 20,422; large 41,207 → 90,009 at `coherence_p2` 0.8), velocities unchanged (0.8 mm/yr). | about the same |
| `filtering.coherence_p2` | 0.7 | 2.3–2.6 times the points of 0.8 (53,865 small, 208,610 large); under 1 mm/yr difference, none beyond 5 mm/yr. | +6 min small, +11 min large |
| `filtering.apply_aps_filtering` | true | Without it the noise rises from 5.8 to 11.6 mm (small) and 7.4 to 11.0 mm (large); velocities agree to 0.7 and 1.5 mm/yr. Needs a dense first-order set: earlier runs with 64–106 points failed the variogram fit. | negligible |

**Best datasets:** `small_ps_sb3_c80_g0_p2c70pl_aps` and `large_ps_sb3_c80_g0_p2c70pl_aps`.

**Caveats**

- Agreement between runs shows consistency, not accuracy. Nothing here is checked against the descending track or MiaplPy.
- On the large area the cluster on the north-east outer flank differs between `large_ds_sb3_c50_g0_mpl70s20_p1` (about −0.5 cm/yr) and `large_ps_sb3_c80_g0_p2c80pl_aps` (about −1.2 cm/yr; `p2c70pl` is closer to the latter, −0.5 to −1 cm/yr). It is weakly connected to the rest of the network; which value is right is open. Over all 48,786 shared pixels these two runs differ by 2.5 mm/yr (std), 5.9% by more than 5 mm/yr.
- The strong signal (to −27 mm/yr) lies on the inner caldera walls and floor deposits, with sharp boundaries. Whether all of it is real motion or partly unwrapping offsets between clusters is not settled.

## Images

Insarmaps screenshots, all with the same settings: reference point −8.23451, 117.95983 (pin), color scale −1.5 to 1.5 cm/yr, elevation contours, pixel size 3. Click an image for full size. "live" opens the dataset in insarmaps with these settings; "pic" is the uploaded SARvey plot directory; "SARvey" is SARvey's own velocity plot in radar coordinates.

### Small — steps 1–2 (first-order points only)

| Run | Change from baseline | First-order points | Final points | Noise (mm) | Wall time (min) | Verdict |
|---|---|---|---|---|---|---|
| `small_ps_sb3_c80_g0_p1` | PS baseline | 11,103 | 11,103 | 8.8 | 6 | good |
| `small_ps_sb3_c90_g0_p1` | `coherence_p1` 0.9 | 1,901 | 1,901 | 8.7 | 2 | bad: block offsets |
| `small_ps_sb3_c70_g0_p1` | `coherence_p1` 0.7 | 22,838 | 22,838 | 8.9 | 24 | good, slow |
| `small_ps_sb3_c80_g200_p1` | `grid_size` 200 m | 46 | 46 | 9.1 | 1 | unusable |
| `small_ps_star_c80_g0_p1` | star network | 9,052 | 9,052 | 12.4 | 3 | good, noisier |
| `small_ds_sb3_c50_g0_mpl80s20_p1` | DS, mask PL coherence ≥ 0.8 | 8,900 | 8,900 | 9.0 | 4 | bad: block offset |
| `small_ds_sb3_c50_g0_mpl70s20_p1` | DS, mask PL coherence ≥ 0.7 | 24,433 | 24,433 | 8.5 | 11 | good |
| `small_ds_sb3_c50_g0_mpl60s20_p1` | DS, mask PL coherence ≥ 0.6 | 45,466 | 45,466 | 8.6 | 19 | good |
| `small_ds_sb3_c95_g0_p1` | DS, no mask, `coherence_p1` 0.95 | 38,527 | 38,527 | 8.0 | 16 | good, mixed selection |

|   |   |
|---|---|
| `small_ps_sb3_c80_g0_p1`<br>PS baseline — 11,103 points, noise 8.8 mm — good<br><a href="images/insarmaps/small_ps_sb3_c80_g0_p1.jpg"><img src="images/insarmaps/small_ps_sb3_c80_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0825E11795_S0825E11799_S0822E11799_small_ps_sb3_c80_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c80_g0_p1/pic) · [SARvey](images/velocity/small_ps_sb3_c80_g0_p1.jpg) | `small_ps_sb3_c90_g0_p1`<br>`coherence_p1` 0.9 — 1,901 points, noise 8.7 mm — bad: block offsets<br><a href="images/insarmaps/small_ps_sb3_c90_g0_p1.jpg"><img src="images/insarmaps/small_ps_sb3_c90_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11796_S0825E11796_S0825E11799_S0822E11799_small_ps_sb3_c90_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c90_g0_p1/pic) · [SARvey](images/velocity/small_ps_sb3_c90_g0_p1.jpg) |
| `small_ps_sb3_c70_g0_p1`<br>`coherence_p1` 0.7 — 22,838 points, noise 8.9 mm — good, slow<br><a href="images/insarmaps/small_ps_sb3_c70_g0_p1.jpg"><img src="images/insarmaps/small_ps_sb3_c70_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0825E11795_S0825E11799_S0822E11799_small_ps_sb3_c70_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c70_g0_p1/pic) · [SARvey](images/velocity/small_ps_sb3_c70_g0_p1.jpg) | `small_ps_sb3_c80_g200_p1`<br>`grid_size` 200 m — 46 points, noise 9.1 mm — unusable<br><a href="images/insarmaps/small_ps_sb3_c80_g200_p1.jpg"><img src="images/insarmaps/small_ps_sb3_c80_g200_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11796_S0825E11796_S0825E11799_S0822E11799_small_ps_sb3_c80_g200_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c80_g200_p1/pic) · [SARvey](images/velocity/small_ps_sb3_c80_g200_p1.jpg) |
| `small_ps_star_c80_g0_p1`<br>star network — 9,052 points, noise 12.4 mm — good, noisier<br><a href="images/insarmaps/small_ps_star_c80_g0_p1.jpg"><img src="images/insarmaps/small_ps_star_c80_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0825E11795_S0825E11799_S0822E11799_small_ps_star_c80_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_star_c80_g0_p1/pic) · [SARvey](images/velocity/small_ps_star_c80_g0_p1.jpg) | `small_ds_sb3_c50_g0_mpl80s20_p1`<br>DS, mask PL coherence ≥ 0.8 — 8,900 points, noise 9.0 mm — bad: block offset<br><a href="images/insarmaps/small_ds_sb3_c50_g0_mpl80s20_p1.jpg"><img src="images/insarmaps/small_ds_sb3_c50_g0_mpl80s20_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0825E11795_S0825E11799_S0822E11799_small_ds_sb3_c50_g0_mpl80s20_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ds_sb3_c50_g0_mpl80s20_p1/pic) · [SARvey](images/velocity/small_ds_sb3_c50_g0_mpl80s20_p1.jpg) |
| `small_ds_sb3_c50_g0_mpl70s20_p1`<br>DS, mask PL coherence ≥ 0.7 — 24,433 points, noise 8.5 mm — good<br><a href="images/insarmaps/small_ds_sb3_c50_g0_mpl70s20_p1.jpg"><img src="images/insarmaps/small_ds_sb3_c50_g0_mpl70s20_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0826E11795_S0826E11800_S0822E11800_small_ds_sb3_c50_g0_mpl70s20_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ds_sb3_c50_g0_mpl70s20_p1/pic) · [SARvey](images/velocity/small_ds_sb3_c50_g0_mpl70s20_p1.jpg) | `small_ds_sb3_c50_g0_mpl60s20_p1`<br>DS, mask PL coherence ≥ 0.6 — 45,466 points, noise 8.6 mm — good<br><a href="images/insarmaps/small_ds_sb3_c50_g0_mpl60s20_p1.jpg"><img src="images/insarmaps/small_ds_sb3_c50_g0_mpl60s20_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0826E11795_S0826E11800_S0822E11800_small_ds_sb3_c50_g0_mpl60s20_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ds_sb3_c50_g0_mpl60s20_p1/pic) · [SARvey](images/velocity/small_ds_sb3_c50_g0_mpl60s20_p1.jpg) |
| `small_ds_sb3_c95_g0_p1`<br>DS, no mask, `coherence_p1` 0.95 — 38,527 points, noise 8.0 mm — good, mixed selection<br><a href="images/insarmaps/small_ds_sb3_c95_g0_p1.jpg"><img src="images/insarmaps/small_ds_sb3_c95_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0826E11795_S0826E11800_S0822E11800_small_ds_sb3_c95_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ds_sb3_c95_g0_p1/pic) · [SARvey](images/velocity/small_ds_sb3_c95_g0_p1.jpg) |  |

### Small — steps 3–4

| Run | Change from baseline | First-order points | Final points | Noise (mm) | Wall time (min) | Verdict |
|---|---|---|---|---|---|---|
| `small_ps_sb3_c80_g0_p2c80_aps` | steps 3–4, `coherence_p2` 0.8 | 11,103 | 11,507 | 6.0 | 10 | good, few extra points |
| `small_ps_sb3_c80_g0_p2c80pl_aps` | + phase linking | 11,103 | 20,422 | 5.2 | 8 | good |
| `small_ps_sb3_c80_g0_p2c70pl_aps` | + phase linking, `coherence_p2` 0.7 | 11,103 | 53,865 | 5.8 | 14 | **best (small)** |
| `small_ps_sb3_c80_g0_p2c70pl_noaps` | same, no atmospheric filter | 11,103 | 53,955 | 11.6 | 15 | noise doubled |
| `small_ps_sb5_c80_g0_p2c70pl_aps` | same with `num_ifgs` 5 | 11,145 | 53,514 | 5.6 | 16 | no gain |

|   |   |
|---|---|
| `small_ps_sb3_c80_g0_p2c80_aps`<br>steps 3–4, `coherence_p2` 0.8 — 11,507 points, noise 6.0 mm — good, few extra points<br><a href="images/insarmaps/small_ps_sb3_c80_g0_p2c80_aps.jpg"><img src="images/insarmaps/small_ps_sb3_c80_g0_p2c80_aps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0825E11795_S0825E11799_S0822E11799_small_ps_sb3_c80_g0_p2c80_aps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c80_g0_p2c80_aps/pic) · [SARvey](images/velocity/small_ps_sb3_c80_g0_p2c80_aps.jpg) | `small_ps_sb3_c80_g0_p2c80pl_aps`<br>+ phase linking — 20,422 points, noise 5.2 mm — good<br><a href="images/insarmaps/small_ps_sb3_c80_g0_p2c80pl_aps.jpg"><img src="images/insarmaps/small_ps_sb3_c80_g0_p2c80pl_aps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0825E11795_S0825E11799_S0822E11799_small_ps_sb3_c80_g0_p2c80pl_aps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c80_g0_p2c80pl_aps/pic) · [SARvey](images/velocity/small_ps_sb3_c80_g0_p2c80pl_aps.jpg) |
| `small_ps_sb3_c80_g0_p2c70pl_aps`<br>+ phase linking, `coherence_p2` 0.7 — 53,865 points, noise 5.8 mm — **best (small)**<br><a href="images/insarmaps/small_ps_sb3_c80_g0_p2c70pl_aps.jpg"><img src="images/insarmaps/small_ps_sb3_c80_g0_p2c70pl_aps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0826E11795_S0826E11799_S0822E11799_small_ps_sb3_c80_g0_p2c70pl_aps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c80_g0_p2c70pl_aps/pic) · [SARvey](images/velocity/small_ps_sb3_c80_g0_p2c70pl_aps.jpg) | `small_ps_sb3_c80_g0_p2c70pl_noaps`<br>same, no atmospheric filter — 53,955 points, noise 11.6 mm — noise doubled<br><a href="images/insarmaps/small_ps_sb3_c80_g0_p2c70pl_noaps.jpg"><img src="images/insarmaps/small_ps_sb3_c80_g0_p2c70pl_noaps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0826E11795_S0826E11799_S0822E11799_small_ps_sb3_c80_g0_p2c70pl_noaps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb3_c80_g0_p2c70pl_noaps/pic) · [SARvey](images/velocity/small_ps_sb3_c80_g0_p2c70pl_noaps.jpg) |
| `small_ps_sb5_c80_g0_p2c70pl_aps`<br>same with `num_ifgs` 5 — 53,514 points, noise 5.6 mm — no gain<br><a href="images/insarmaps/small_ps_sb5_c80_g0_p2c70pl_aps.jpg"><img src="images/insarmaps/small_ps_sb5_c80_g0_p2c70pl_aps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2385/117.9760/14.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0822E11795_S0825E11795_S0825E11799_S0822E11799_small_ps_sb5_c80_g0_p2c70pl_aps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_small_ps_sb5_c80_g0_p2c70pl_aps/pic) · [SARvey](images/velocity/small_ps_sb5_c80_g0_p2c70pl_aps.jpg) |  |

### Large — steps 1–2 (first-order points only)

| Run | Change from baseline | First-order points | Final points | Noise (mm) | Wall time (min) | Verdict |
|---|---|---|---|---|---|---|
| `large_ps_sb3_c80_g0_p1` | PS baseline | 39,696 | 39,696 | 15.4 | 33 | good |
| `large_ps_sb3_c90_g0_p1` | `coherence_p1` 0.9 | 7,696 | 7,696 | 12.4 | 7 | sparse; 7% differ > 5 mm/yr |
| `large_ps_star_c80_g0_p1` | star network | 40,216 | 40,216 | 13.8 | 21 | good |
| `large_ds_sb3_c50_g0_mpl80s20_p1` | DS, mask PL coherence ≥ 0.8 | 49,134 | 49,134 | 8.1 | 30 | bad: block offsets |
| `large_ds_sb3_c50_g0_mpl70s20_p1` | DS, mask PL coherence ≥ 0.7 | 116,583 | 116,583 | 7.1 | 85 | mostly good, slow; NE flank differs |

|   |   |
|---|---|
| `large_ps_sb3_c80_g0_p1`<br>PS baseline — 39,696 points, noise 15.4 mm — good<br><a href="images/insarmaps/large_ps_sb3_c80_g0_p1.jpg"><img src="images/insarmaps/large_ps_sb3_c80_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11803_S0820E11803_large_ps_sb3_c80_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ps_sb3_c80_g0_p1/pic) · [SARvey](images/velocity/large_ps_sb3_c80_g0_p1.jpg) | `large_ps_sb3_c90_g0_p1`<br>`coherence_p1` 0.9 — 7,696 points, noise 12.4 mm — sparse; 7% differ > 5 mm/yr<br><a href="images/insarmaps/large_ps_sb3_c90_g0_p1.jpg"><img src="images/insarmaps/large_ps_sb3_c90_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0821E11795_S0828E11795_S0828E11802_S0821E11802_large_ps_sb3_c90_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ps_sb3_c90_g0_p1/pic) · [SARvey](images/velocity/large_ps_sb3_c90_g0_p1.jpg) |
| `large_ps_star_c80_g0_p1`<br>star network — 40,216 points, noise 13.8 mm — good<br><a href="images/insarmaps/large_ps_star_c80_g0_p1.jpg"><img src="images/insarmaps/large_ps_star_c80_g0_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11803_S0820E11803_large_ps_star_c80_g0_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ps_star_c80_g0_p1/pic) · [SARvey](images/velocity/large_ps_star_c80_g0_p1.jpg) | `large_ds_sb3_c50_g0_mpl80s20_p1`<br>DS, mask PL coherence ≥ 0.8 — 49,134 points, noise 8.1 mm — bad: block offsets<br><a href="images/insarmaps/large_ds_sb3_c50_g0_mpl80s20_p1.jpg"><img src="images/insarmaps/large_ds_sb3_c50_g0_mpl80s20_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11804_S0820E11804_large_ds_sb3_c50_g0_mpl80s20_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ds_sb3_c50_g0_mpl80s20_p1/pic) · [SARvey](images/velocity/large_ds_sb3_c50_g0_mpl80s20_p1.jpg) |
| `large_ds_sb3_c50_g0_mpl70s20_p1`<br>DS, mask PL coherence ≥ 0.7 — 116,583 points, noise 7.1 mm — mostly good, slow; NE flank differs<br><a href="images/insarmaps/large_ds_sb3_c50_g0_mpl70s20_p1.jpg"><img src="images/insarmaps/large_ds_sb3_c50_g0_mpl70s20_p1.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11804_S0820E11804_large_ds_sb3_c50_g0_mpl70s20_p1&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ds_sb3_c50_g0_mpl70s20_p1/pic) · [SARvey](images/velocity/large_ds_sb3_c50_g0_mpl70s20_p1.jpg) |  |

### Large — steps 3–4

| Run | Change from baseline | First-order points | Final points | Noise (mm) | Wall time (min) | Verdict |
|---|---|---|---|---|---|---|
| `large_ps_sb3_c80_g0_p2c80_aps` | steps 3–4, `coherence_p2` 0.8 | 39,696 | 41,207 | 6.1 | 47 | good, few extra points |
| `large_ps_sb3_c80_g0_p2c80pl_aps` | + phase linking | 39,696 | 90,009 | 7.9 | 53 | good |
| `large_ps_sb3_c80_g0_p2c70pl_aps` | + phase linking, `coherence_p2` 0.7 | 39,696 | 208,610 | 7.4 | 64 | **best (large)** |
| `large_ps_sb3_c80_g0_p2c70pl_noaps` | same, no atmospheric filter | 39,696 | 209,018 | 11.0 | 56 | noise up by half |

|   |   |
|---|---|
| `large_ps_sb3_c80_g0_p2c80_aps`<br>steps 3–4, `coherence_p2` 0.8 — 41,207 points, noise 6.1 mm — good, few extra points<br><a href="images/insarmaps/large_ps_sb3_c80_g0_p2c80_aps.jpg"><img src="images/insarmaps/large_ps_sb3_c80_g0_p2c80_aps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11803_S0820E11803_large_ps_sb3_c80_g0_p2c80_aps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ps_sb3_c80_g0_p2c80_aps/pic) · [SARvey](images/velocity/large_ps_sb3_c80_g0_p2c80_aps.jpg) | `large_ps_sb3_c80_g0_p2c80pl_aps`<br>+ phase linking — 90,009 points, noise 7.9 mm — good<br><a href="images/insarmaps/large_ps_sb3_c80_g0_p2c80pl_aps.jpg"><img src="images/insarmaps/large_ps_sb3_c80_g0_p2c80pl_aps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11803_S0820E11803_large_ps_sb3_c80_g0_p2c80pl_aps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ps_sb3_c80_g0_p2c80pl_aps/pic) · [SARvey](images/velocity/large_ps_sb3_c80_g0_p2c80pl_aps.jpg) |
| `large_ps_sb3_c80_g0_p2c70pl_aps`<br>+ phase linking, `coherence_p2` 0.7 — 208,610 points, noise 7.4 mm — **best (large)**<br><a href="images/insarmaps/large_ps_sb3_c80_g0_p2c70pl_aps.jpg"><img src="images/insarmaps/large_ps_sb3_c80_g0_p2c70pl_aps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11803_S0820E11803_large_ps_sb3_c80_g0_p2c70pl_aps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ps_sb3_c80_g0_p2c70pl_aps/pic) · [SARvey](images/velocity/large_ps_sb3_c80_g0_p2c70pl_aps.jpg) | `large_ps_sb3_c80_g0_p2c70pl_noaps`<br>same, no atmospheric filter — 209,018 points, noise 11.0 mm — noise up by half<br><a href="images/insarmaps/large_ps_sb3_c80_g0_p2c70pl_noaps.jpg"><img src="images/insarmaps/large_ps_sb3_c80_g0_p2c70pl_noaps.jpg" width="460"></a><br>[live](http://149.165.153.50/start/-8.2455/117.9935/13.1?startDataset=S1_asc_083_sarvey_20141023-20240714_S0820E11795_S0829E11795_S0829E11803_S0820E11803_large_ps_sb3_c80_g0_p2c70pl_noaps&flyToDatasetCenter=false&refPointLat=-8.23451&refPointLon=117.95983&autoColorScale=false&minScale=-1.5&maxScale=1.5&pixelSize=3&contours=true) · [pic](http://149.165.154.65/data/HDF5EOS/TamboraSenA83/sarvey/outputs_large_ps_sb3_c80_g0_p2c70pl_noaps/pic) · [SARvey](images/velocity/large_ps_sb3_c80_g0_p2c70pl_noaps.jpg) |

## Agreement between runs

Velocity difference at common pixels, median difference removed.

### Small

| Pair | Common pixels | Std (mm/yr) | Differ by > 5 mm/yr |
|---|---|---|---|
| PS c80 vs PS c70 | 11,063 | 1.1 | 1.2% |
| PS c80 sb3 vs star | 6,080 | 0.8 | 0.0% |
| DS mpl60 vs DS mpl70 | 24,426 | 1.3 | 0.3% |
| DS c95 vs PS c80 | 906 | 1.0 | 0.0% |
| PS c80 vs PS c90 | 1,896 | 6.4 | 21.5% |
| DS mpl70 vs DS mpl80 | 8,899 | 3.2 | 27.3% |
| PS c80 vs PS c80 g200 | 45 | 34.2 | 71.1% |
| steps 3–4 runs, each other and vs PS c80 p1 | all | 0.4–1.0 | 0.0% |
| steps 3–4 runs vs DS mpl70 | | 1.2–1.4 | up to 2% |

### Large

| Pair | Common pixels | Std (mm/yr) | Differ by > 5 mm/yr |
|---|---|---|---|
| PS c80 sb3 vs star | 25,621 | 1.9 | 1.7% |
| PS c80 vs PS c90 | 7,685 | 2.1 | 7.0% |
| DS mpl70 vs DS mpl80 | 49,116 | 3.5 | 21.3% |
| DS mpl70 vs PS c80 | 181 | 1.4 | 0.6% |
| p2c80 vs p2c80pl | 41,207 | 0.8 | 0.0% |
| p2c80 vs PS c80 p1 | 39,696 | 1.3 | 2.9% |
| p2c80pl vs DS mpl70 | 48,786 | 2.5 | 5.9% |
| p2c70pl vs p2c80pl | 90,009 | 0.9 | 0.0% |
| p2c70pl vs PS c80 p1 | 39,696 | 1.3 | 0.2% |
| p2c70pl vs DS mpl70 | 109,766 | 1.9 | 7.3% |
| p2c70pl aps vs noaps | 207,519 | 1.5 | 0.2% |

## What the two areas have in common, and what differs

- **Sparse first-order sets fail on both.** `c90` and the DS mask at 0.8 produce block offsets; the dense runs agree.
- **PS and DS pixels barely overlap** (57 shared pixels on small, 181 on large), so phase linking adds coverage, not redundancy.
- **Noise before the atmospheric filter is higher on the large area** (15 mm against 9 mm for PS `c80`): more atmosphere across 9 km and 1,400 m of relief. After the filter both are 6–7 mm; without it the steps 3–4 runs are at 11–12 mm on both.
- **Cost grows faster than area.** PS `c80` steps 0–2: 6 min on small, 33 min on large (3.6 times the points). DS `mpl70`: 11 min and 85 min. Step 1 dominates.
- **The DS mask at 0.8 misses the fast-moving pixels** on the large area (5th percentile −9 mm/yr against −27 for PS); at 0.7 it is −15.

## Setup

| Item | Value |
|---|---|
| Stack | `TamboraSenA83/miaplpy_201410_202605`, 233 dates, 2014-10-23 to 2024-07-14 |
| Area `small` | lat −8.252 to −8.225, lon 117.961 to 117.991 (259 × 1396 pixels) |
| Area `large` | lat −8.278 to −8.213, lon 117.953 to 118.034 (640 × 2874 pixels) |
| Acquisition gaps | median 12 days; longest 108, 84 and 48 days in late 2022 to early 2023 |
| Common settings | `max_tbase: 100`, `num_nearest_neighbours: 30`, `velocity_bound: 0.1`, `dem_error_bound: 100`, `point_median_coherence: 0.6`, `arc_unwrapping_coherence: 0.6`, `spatial_unwrapping_method: puma`, 40 cores |
| Run directory | `$SCRATCHDIR/TamboraSenA83/sarvey/` (`config_<tag>.json`, `outputs_<tag>/`) |

Tag: `<area>_<ps|ds>_<network>_c<coherence_p1 ×100>_g<grid_size>[_m<mask>]_<p1 | p2c<coherence_p2 ×100>[pl]_<aps|noaps>>`. `mpl70s20` is a mask of phase-linking coherence ≥ 0.70 and more than 20 siblings; `pl` means phase-linking results are used in steps 3–4. The tag is the suffix of the insarmaps dataset name.

DS first-order runs use an SLC stack rebuilt from the MiaplPy phase-linked amplitude and phase, because SARvey reads phase-linking results only in steps 3–4. On that stack SARvey's temporal coherence is inflated, so points are selected by the mask and `coherence_p1: 0.5` is only a floor.

Time-series noise is the standard deviation around a linear fit after removing the spatial median of each date, median over points. Wall times are with two or three runs sharing the node. `large_ps_sb3_c80_g0_p2c70pl_noaps` was stopped in step 4 by an interactive-session time limit; its steps 3–4 were rerun alone on 2026-12-12 (wall time = steps 0–2 of the first run plus the rerun).

## Files

| Path | Content |
|---|---|
| `images/insarmaps/<tag>.jpg` | insarmaps screenshots |
| `images/velocity/<tag>.jpg` | SARvey velocity plots (step 4 where run, else step 2) |
| `configs/config_<tag>.json` | config of every run |
| `scripts/sarvey_scripts/` | run drivers, phase-linking input builder, statistics, ingest |
| `scripts/make_insarmaps_images.bash` | screenshots for all or given tags |
| `scripts/collect.bash` | copies configs, scripts and velocity plots from the project |
| `scripts/build_report.py` | writes this file |

The longer discussion of the small-area runs is in `$SCRATCHDIR/TamboraSenA83/sarvey_small_summary.md`.
