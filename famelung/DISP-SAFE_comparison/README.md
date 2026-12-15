# DISP-S1 vs minsarIsce3App SAFE vs minsarApp MiaplPy: Colima, Puna, Popocatépetl, Kīlauea

## Summary

Four volcanic areas were processed for 2022-01 to 2026-03 in three ways: OPERA DISP-S1 products, minsarIsce3App from SAFE (ISCE3 CSLCs + Dolphin), and minsarApp with MiaplPy. None of the runs has a tropospheric correction. The deformation patterns of SAFE and DISP-S1 agree at Kīlauea, Puna and Popocatépetl, but Colima differs strongly, and the Dolphin settings of the two differ in unwrapper, phase-linking ministack, strides (Hawaii) and phase-linking window (Colima).

## Conclusion

SAFE and DISP-S1 are not yet like-for-like: the SAFE runs phase-link in ministacks of 15, while DISP-S1 uses ministacks of 100 and interpolates low-coherence pixels before unwrapping. The unwrappers also differ (whirlwind vs SNAPHU), but they perform alike and are not changed in the rerun. Colima's DISP-S1 frame also uses a larger window (8×16) and one more interferogram per date. A SAFE rerun with the DISP-S1 settings (commands below) is needed before the remaining differences can be attributed to the input data. The Colima MiaplPy run failed and has no product.

## Runs

| Area | AOI | Track | DISP-S1 | SAFE | MiaplPy |
|---|---|---|---|---|---|
| Colima | 19.456:19.615,-103.666:-103.573 | A49 | ColimaDISPS1SenA49 | ColimaSAFESenA49 | ColimaSenA49: failed (ESD) |
| Puna | 19.45:19.51,-154.915:-154.835 | A124 | HawaiiPunaDISPS1SenA124 | HawaiiPunaSAFESenA124 | HawaiiPunaSenA124 |
| Popocatépetl | 18.985:19.054,-98.686:-98.58 | D143 | PopoDISPS1SenD143 | PopoSAFESenD143 | PopoSenD143 |
| Kīlauea | 19.28:19.4,-155.355:-155.200 | A124 | HawaiiKilaueaDISPS1SenA124 | HawaiiKilaueaSAFESenA124 | HawaiiKilaueaSenA124 |

## Commands

The runs differ only in `--data-type` (safe, disp-s1) or the processor (minsarApp with `--miaplpy`); troposphere is off in all of them.

```
minsarIsce3App.bash 19.456:19.615,-103.666:-103.573 Colima --flight-dir asc --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331
minsarIsce3App.bash $TE/ColimaSAFESenA49.template --start dolphin_wrapped
minsarIsce3App.bash 19.456:19.615,-103.666:-103.573 Colima --flight-dir asc --data-type disp-s1 --start-date 20220101 --end-date 20260331
minsarIsce3App.bash 19.45:19.51,-154.915:-154.835 HawaiiPuna --flight-dir asc --relative-orbit 124 --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331
minsarIsce3App.bash 19.45:19.51,-154.915:-154.835 HawaiiPuna --flight-dir asc --relative-orbit 124 --data-type disp-s1 --start-date 20220101 --end-date 20260331
minsarIsce3App.bash 18.985:19.054,-98.686:-98.58 Popo --flight-dir desc --relative-orbit 143 --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331
minsarIsce3App.bash 18.985:19.054,-98.686:-98.58 Popo --flight-dir desc --relative-orbit 143 --data-type disp-s1 --start-date 20220101 --end-date 20260331
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea --flight-dir asc --relative-orbit 124 --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea --flight-dir asc --relative-orbit 124 --data-type disp-s1 --start-date 20220101 --end-date 20260331
minsarApp.bash 19.456:19.615,-103.666:-103.573 Colima --flight-dir asc --start-date 20220101 --end-date 20260331 --miaplpy --mintpy.troposphericDelay.method no
minsarApp.bash 19.45:19.51,-154.915:-154.835 HawaiiPuna --flight-dir asc --relative-orbit 124 --start-date 20220101 --end-date 20260331 --miaplpy --mintpy.troposphericDelay.method no
minsarApp.bash 18.985:19.054,-98.686:-98.58 Popo --flight-dir desc --relative-orbit 143 --start-date 20220101 --end-date 20260331 --miaplpy --mintpy.troposphericDelay.method no
minsarApp.bash 19.28:19.4,-155.355:-155.200 HawaiiKilauea --flight-dir asc --relative-orbit 124 --start-date 20220101 --end-date 20260331 --miaplpy --mintpy.troposphericDelay.method no
```

## Results

Colour scales are automatic per dataset, so colours are not comparable between images; read the scale bar.

### Colima (A49)

| SAFE | DISP-S1 |
|---|---|
| ![](images/insarmaps/colima_safe.jpg) | ![](images/insarmaps/colima_disp.jpg) |
| [insarmaps](http://149.165.153.50/start/19.5354/-103.6195/11.9?flyToDatasetCenter=false&startDataset=S1_asc_049_dolphin_13-25_3-6_20220112-20260328_N1946W10367_N1962W10367_N1962W10357_N1946W10357) | [insarmaps](http://149.165.153.50/start/19.5354/-103.6193/11.9?flyToDatasetCenter=false&startDataset=S1_asc_049_dispS1_20220112-20260328_N1946W10367_N1961W10367_N1961W10357_N1946W10357) |

MiaplPy: no product. `run_07_pairs_misreg` stopped with `Coherence threshold too strict. No points left for reliable ESD estimate` (pair 20250905_20260115).

### Puna (A124)

| SAFE | DISP-S1 |
|---|---|
| ![](images/insarmaps/hawaiipuna_safe.jpg) | ![](images/insarmaps/hawaiipuna_disp.jpg) |
| [insarmaps](http://149.165.153.50/start/19.4800/-154.8750/13.2?flyToDatasetCenter=false&startDataset=S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1945W15492_N1951W15492_N1951W15483_N1945W15483) | [insarmaps](http://149.165.153.50/start/19.4799/-154.8748/13.2?flyToDatasetCenter=false&startDataset=S1_asc_124_dispS1_20220105-20260327_N1945W15491_N1951W15491_N1951W15483_N1945W15483) |

| MiaplPy | MintPy |
|---|---|
| ![](images/insarmaps/hawaiipuna_miaplpy.jpg) | ![](images/insarmaps/hawaiipuna_mintpy.jpg) |
| [insarmaps](http://149.165.153.50/start/19.4797/-154.8757/12.7?flyToDatasetCenter=false&startDataset=S1_asc_124_miaplpy_7-24_20220105-20260327_N1944W15491_N1945W15482_N1952W15484_N1951W15493_Del4DS) | [insarmaps](http://149.165.153.50/start/19.4891/-154.7820/10.2?flyToDatasetCenter=false&startDataset=S1_asc_124_mintpy_4-16_20220105-20260327_N1965W15517_N1965W15439_N1933W15439_N1933W15517) |

### Popocatépetl (D143)

| SAFE | DISP-S1 |
|---|---|
| ![](images/insarmaps/popo_safe.jpg) | ![](images/insarmaps/popo_disp.jpg) |
| [insarmaps](http://149.165.153.50/start/19.0195/-98.6330/13.1?flyToDatasetCenter=false&startDataset=S1_desc_143_dolphin_13-25_3-6_20220106-20260328_N1898W09869_N1905W09869_N1905W09858_N1898W09858) | [insarmaps](http://149.165.153.50/start/19.0195/-98.6330/13.1?flyToDatasetCenter=false&startDataset=S1_desc_143_dispS1_20220106-20260328_N1899W09869_N1905W09869_N1905W09858_N1899W09858) |

| MiaplPy | MintPy |
|---|---|
| ![](images/insarmaps/popo_miaplpy.jpg) | ![](images/insarmaps/popo_mintpy.jpg) |
| [insarmaps](http://149.165.153.50/start/19.0195/-98.6335/12.4?flyToDatasetCenter=false&startDataset=S1_desc_143_miaplpy_7-24_20220106-20260328_N1905W09857_N1907W09868_N1899W09870_N1897W09858_Del4DS) | [insarmaps](http://149.165.153.50/start/19.0113/-98.6499/9.1?flyToDatasetCenter=false&startDataset=S1_desc_143_mintpy_4-16_20220106-20260328_N1930W09947_N1930W09783_N1872W09783_N1872W09947) |

### Kīlauea (A124)

| SAFE | DISP-S1 |
|---|---|
| ![](images/insarmaps/hawaiikilauea_safe.jpg) | ![](images/insarmaps/hawaiikilauea_disp.jpg) |
| [insarmaps](http://149.165.153.50/start/19.3400/-155.2775/12.2?flyToDatasetCenter=false&startDataset=S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1928W15536_N1940W15536_N1940W15520_N1928W15520) | [insarmaps](http://149.165.153.50/start/19.3399/-155.2774/12.2?flyToDatasetCenter=false&startDataset=S1_asc_124_dispS1_20220105-20260327_N1928W15535_N1940W15535_N1940W15520_N1928W15520) |

| MiaplPy | MintPy |
|---|---|
| ![](images/insarmaps/hawaiikilauea_miaplpy.jpg) | ![](images/insarmaps/hawaiikilauea_mintpy.jpg) |
| [insarmaps](http://149.165.153.50/start/19.3396/-155.2795/11.7?flyToDatasetCenter=false&startDataset=S1_asc_124_miaplpy_7-24_20220105-20260327_N1925W15535_N1928W15519_N1943W15521_N1940W15537_Del4DS) | [insarmaps](http://149.165.153.50/start/19.2092/-155.5332/10.0?flyToDatasetCenter=false&startDataset=S1_asc_124_mintpy_4-16_20220105-20260327_N1946W15599_N1946W15507_N1896W15507_N1896W15599) |

## Dolphin parameters: SAFE vs DISP-S1

SAFE values are from `dolphin_config.yaml` of each SAFE project; DISP-S1 values from `metadata/dolphin_workflow_config` of the downloaded products (dolphin as run by the OPERA PGE, including the frame overrides). Full files are in `configs/`, the diff is made by `scripts/compare_dolphin_configs.py`. Parameters that only control parallelism or output format are left out.

**Bold** rows change the result.

| Parameter | SAFE | DISP-S1 | Areas |
|---|---|---|---|
| unwrap_options.unwrap_method | whirlwind | snaphu | all (perform alike) |
| **unwrap_options.preprocess_options.interpolation_cor_threshold** | 0.3 | 0.001 Colima, 0.01 Hawaii, 0.05 Popo | all |
| **unwrap_options.preprocess_options.interpolation_similarity_threshold** | 0.25 | 0.4 Colima, 0.1 Hawaii (Popo 0.25, same) | Colima, Hawaii |
| **unwrap_options.preprocess_options.max_radius** | 71 | 150 | all |
| **phase_linking.ministack_size** | 15 | 100 | all |
| **phase_linking.max_num_compressed** | 10 | 100 | all |
| phase_linking.compressed_slc_plan | always_first | last_per_ministack | all |
| phase_linking.output_reference_idx | none | 4 | all |
| **phase_linking.half_window (y, x)** | 6, 12 | 8, 16 | Colima |
| **interferogram_network.max_bandwidth** | 3 | 4 | Colima |
| **output_options.strides (y, x)** | 1, 4 | 3, 6 | Hawaii (Puna, Kīlauea) |
| **timeseries_options.correlation_threshold** | 0.2 | 0.0 | all |
| timeseries_options.apply_mask_to_timeseries | true | false | all |
| snaphu ntiles / tile_overlap | 1×1 / 0 | 5×5 / 400 | all (full frame vs small AOI) |
| reference point | MinSAR reference point | HIGH_COHERENCE (disp-s1-reformat) | all |
| solid-earth tide | not removed | removed by disp-s1-reformat | all |

The same in both: amplitude dispersion threshold 0.2, SHP test glrt with alpha 0.001, EMI (use_evd false), Colima, Popo strides 3×6, no tropospheric or ionospheric correction.

## Rerun SAFE with the DISP-S1 settings

The rerun starts at `dolphin_wrapped`, so the existing CSLCs are reused. Output goes to a new Dolphin directory and the HE5 name gets `dolphinDispS1Downloaded`, so the earlier SAFE products and their insarmaps datasets stay. Unwrapping stays with whirlwind. All four set the DISP-S1 preset and the timeseries threshold; Colima adds its window and bandwidth, Hawaii the 3×6 strides, and each area its DISP-S1 interpolation thresholds.

```
minsarIsce3App.bash $TE/ColimaSAFESenA49.template --start dolphin_wrapped --dolphin-dir dolphin_displike --dolphin-config disp-s1-downloaded --half-window 8 16 --interferogram-network.max-bandwidth 4 --unwrap-options.preprocess-options.interpolation-cor-threshold 0.001 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.4 --unwrap-options.preprocess-options.max-radius 150 --timeseries-options.correlation-threshold 0.0
minsarIsce3App.bash $TE/HawaiiPunaSAFESenA124.template --start dolphin_wrapped --dolphin-dir dolphin_displike --dolphin-config disp-s1-downloaded --stride 3 6 --unwrap-options.preprocess-options.interpolation-cor-threshold 0.01 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.1 --unwrap-options.preprocess-options.max-radius 150 --timeseries-options.correlation-threshold 0.0
minsarIsce3App.bash $TE/PopoSAFESenD143.template --start dolphin_wrapped --dolphin-dir dolphin_displike --dolphin-config disp-s1-downloaded --unwrap-options.preprocess-options.interpolation-cor-threshold 0.05 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.25 --unwrap-options.preprocess-options.max-radius 150 --timeseries-options.correlation-threshold 0.0
minsarIsce3App.bash $TE/HawaiiKilaueaSAFESenA124.template --start dolphin_wrapped --dolphin-dir dolphin_displike --dolphin-config disp-s1-downloaded --stride 3 6 --unwrap-options.preprocess-options.interpolation-cor-threshold 0.01 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.1 --unwrap-options.preprocess-options.max-radius 150 --timeseries-options.correlation-threshold 0.0
```

## Detailed conclusions

**Kīlauea.** All three methods show the same uplift pattern north-west of the caldera, up to about 25 cm/yr in DISP-S1 and SAFE and 23 cm/yr in MiaplPy. SAFE (1×4 strides) leaves holes in the fastest-moving, least coherent part, where DISP-S1 (interpolation of low-coherence pixels, 3×6 strides) is continuous. MiaplPy covers the area with a dense DS field plus sparse points in the low-coherence north-east.

**Puna.** SAFE and DISP-S1 both show subsidence along the 2018 eruptive fissure zone and on the north-east lava flow. The signal is clearer in DISP-S1 (scale ±3.2 cm/yr vs ±4.5 cm/yr in SAFE). SAFE, at 10×20 m, keeps more small patches in the vegetated west. MiaplPy shows the same fissure-zone subsidence but weaker; its colour scale is stretched by a fast-moving patch at the coast.

**Popocatépetl.** SAFE and DISP-S1 agree: two subsidence areas west and south-west of the crater and a small uplift patch to the north-east, with similar rates (scales ±2.5 and ±2.4 cm/yr). DISP-S1 masks more of the outer flanks and is noisier in the south. MiaplPy has much sparser coverage and does not resolve the two subsidence areas.

**Colima.** This is where SAFE and DISP-S1 differ most. DISP-S1 shows subsidence lobes on the summit of Volcán de Colima (down to about -3 cm/yr) and positive LOS rates on the lower southern flanks. SAFE shows only a faint trace of the summit subsidence and a positive patch on the east flank of Nevado de Colima. Colima's DISP-S1 frame uses a larger phase-linking window (8×16), a wider network (bandwidth 4) and aggressive interpolation before unwrapping (cor threshold 0.001), so these settings are the first suspects. The elevation-correlated flank signals in both are likely tropospheric, as no correction was applied.

**SAFE vs DISP-S1 in general.** Two systematic differences apply to all areas. Gaps: SAFE leaves holes where coherence is low, while DISP-S1 interpolates low-coherence pixels before unwrapping (cor threshold 0.001-0.05 vs 0.3, radius 150 vs 71); the unwrapper itself (whirlwind vs SNAPHU) is not expected to matter. Phase linking: SAFE uses ministacks of 15 with up to 10 compressed SLCs, DISP-S1 a single ministack of 100. Hawaii was additionally processed at finer strides in SAFE (1×4 from the custom options), so pixel size differs there. DISP-S1 also removes the solid-earth tide and references to a high-coherence area, which shifts absolute values but not the spatial pattern.

**MiaplPy.** It agrees in pattern at Kīlauea and Puna but gives lower rates and sparser coverage at Popocatépetl. The Colima run failed in ISCE2 topsStack: ESD found no points above the 0.85 coherence threshold for the 4-month pair 20250905_20260115. A rerun needs `topsStack.esdCoherenceThreshold` lowered (e.g. 0.7) or `topsStack.coregistration geometry`.

**Open questions.**
- Does the SAFE rerun with the DISP-S1 settings reproduce the DISP-S1 Colima summit signal? If not, the difference lies in the inputs (COMPASS vs our CSLCs) or the reference point.
- The rerun commands combine `--dolphin-config disp-s1-downloaded` with explicit interpolation thresholds; check with `--dry-run` that the explicit values win.
- The Colima SAFE run first produced a shorter time series (20220605-20251128); the rerun from `dolphin_wrapped` gave the full period. The cause was not investigated.
- DISP-S1 reports `output_reference_idx 4`, the preset sets 0. This changes only the phase-linking output reference, not the time series after inversion.
