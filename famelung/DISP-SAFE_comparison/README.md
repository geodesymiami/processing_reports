# DISP-S1 vs minsarIsce3App SAFE vs minsarApp MiaplPy: Colima, Puna, Popocatépetl, Kīlauea

## Summary

Four volcanic areas were processed for 2022-01 to 2026-03 as OPERA DISP-S1 products, with minsarIsce3App from SAFE (ISCE3 CSLCs + Dolphin), and with minsarApp + MiaplPy, all without tropospheric correction. On one colour scale and one reference point per area, SAFE, SAFE-Rerun1 (SAFE with the DISP-S1 Dolphin settings) and DISP-S1 agree within 0.4 cm/yr at Puna and Popocatépetl. At Kīlauea they agree on the uplift but DISP-S1 is 5 cm/yr lower than SAFE in the south-east, and at Colima DISP-S1 shows the strongest summit subsidence, the first SAFE run less and SAFE-Rerun1 almost none.

## Conclusion

The Dolphin settings explain the gaps of the first SAFE runs (ministacks of 15 vs 100, weaker interpolation of low-coherence pixels before unwrapping), not the rates: SAFE-Rerun1 has the DISP-S1 coverage, but its rates are not closer to DISP-S1 than those of the first SAFE run. Two differences remain that the settings do not explain: the Colima summit subsidence (DISP-S1 -1.2, SAFE -0.7, SAFE-Rerun1 -0.1 cm/yr median) and a long-wavelength gradient at Kīlauea, where DISP-S1 and MintPy agree with each other and differ from SAFE, SAFE-Rerun1 and MiaplPy. Before this version the images used each dataset's own reference point, which hid both. The Colima MiaplPy run failed and has no product.

## Runs

| Area | AOI | Track | DISP-S1 | SAFE | SAFE-Rerun1 | MiaplPy |
|---|---|---|---|---|---|---|
| Colima | 19.456:19.615,-103.666:-103.573 | A49 | ColimaDISPS1SenA49 | ColimaSAFESenA49 | ColimaRerun1SAFESenA49 | ColimaSenA49: failed (ESD) |
| Puna | 19.45:19.51,-154.915:-154.835 | A124 | HawaiiPunaDISPS1SenA124 | HawaiiPunaSAFESenA124 | HawaiiPunaRerun1SAFESenA124 | HawaiiPunaSenA124 |
| Popocatépetl | 18.985:19.054,-98.686:-98.58 | D143 | PopoDISPS1SenD143 | PopoSAFESenD143 | PopoRerun1SAFEDispS1DownloadedSenD143 | PopoSenD143 |
| Kīlauea | 19.28:19.4,-155.355:-155.200 | A124 | HawaiiKilaueaDISPS1SenA124 | HawaiiKilaueaSAFESenA124 | HawaiiKilaueaRerun1SAFESenA124 | HawaiiKilaueaSenA124 |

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

## DISP-S1 vs SAFE vs SAFE-Rerun1

Each area has one fixed colour scale and one reference point for all its images (also MiaplPy and MintPy below): Colima ±3, Puna ±4, Popocatépetl ±2.5, Kīlauea ±25 cm/yr. The reference point is a pixel valid in every dataset of the area with high temporal coherence in all of them (`scripts/common_reference.py`): Colima 19.56713 N, 103.60903 W (lowest coherence of the datasets 0.99), Puna 19.50942 N, 154.85089 W (0.71, MintPy), Popocatépetl 19.04527 N, 98.62784 W (0.74), Kīlauea 19.39904 N, 155.34711 W (0.99).

| Area | DISP-S1 | SAFE | SAFE-Rerun1 |
|---|---|---|---|
| Colima (A49) | [![](images/insarmaps/colima_disp.jpg)](http://149.165.153.50/start/19.5354/-103.6195/11.9?startDataset=S1_asc_049_dispS1_20220112-20260328_N1946W10367_N1961W10367_N1961W10357_N1946W10357&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-3&maxScale=3&refPointLat=19.56713&refPointLon=-103.60903) | [![](images/insarmaps/colima_safe.jpg)](http://149.165.153.50/start/19.5354/-103.6195/11.9?startDataset=S1_asc_049_dolphin_13-25_3-6_20220112-20260328_N1946W10367_N1962W10367_N1962W10357_N1946W10357&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-3&maxScale=3&refPointLat=19.56713&refPointLon=-103.60903) | [![](images/insarmaps/colima_rerun1.jpg)](http://149.165.153.50/start/19.5354/-103.6195/11.9?startDataset=S1_asc_049_dolphin_100-17-33-3-6_20220112-20260328_N1946W10367_N1962W10367_N1962W10357_N1946W10357&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-3&maxScale=3&refPointLat=19.56713&refPointLon=-103.60903) |
| Puna (A124) | [![](images/insarmaps/hawaiipuna_disp.jpg)](http://149.165.153.50/start/19.4799/-154.8750/13.2?startDataset=S1_asc_124_dispS1_20220105-20260327_N1945W15491_N1951W15491_N1951W15483_N1945W15483&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-4&maxScale=4&refPointLat=19.50942&refPointLon=-154.85089) | [![](images/insarmaps/hawaiipuna_safe.jpg)](http://149.165.153.50/start/19.4799/-154.8750/13.2?startDataset=S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1945W15492_N1951W15492_N1951W15483_N1945W15483&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-4&maxScale=4&refPointLat=19.50942&refPointLon=-154.85089) | [![](images/insarmaps/hawaiipuna_rerun1.jpg)](http://149.165.153.50/start/19.4799/-154.8750/13.2?startDataset=S1_asc_124_dolphin_100-13-25-3-6_20220105-20260327_N1945W15492_N1951W15492_N1951W15483_N1945W15483&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-4&maxScale=4&refPointLat=19.50942&refPointLon=-154.85089) |
| Popocatépetl (D143) | [![](images/insarmaps/popo_disp.jpg)](http://149.165.153.50/start/19.0195/-98.6330/13.1?startDataset=S1_desc_143_dispS1_20220106-20260328_N1899W09869_N1905W09869_N1905W09858_N1899W09858&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-2.5&maxScale=2.5&refPointLat=19.04527&refPointLon=-98.62784) | [![](images/insarmaps/popo_safe.jpg)](http://149.165.153.50/start/19.0195/-98.6330/13.1?startDataset=S1_desc_143_dolphin_13-25_3-6_20220106-20260328_N1898W09869_N1905W09869_N1905W09858_N1898W09858&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-2.5&maxScale=2.5&refPointLat=19.04527&refPointLon=-98.62784) | [![](images/insarmaps/popo_rerun1.jpg)](http://149.165.153.50/start/19.0195/-98.6330/13.1?startDataset=S1_desc_143_dolphinDispS1Downloaded_100-13-25-3-6_20220106-20260328_N1898W09869_N1905W09869_N1905W09858_N1898W09858&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-2.5&maxScale=2.5&refPointLat=19.04527&refPointLon=-98.62784) |
| Kīlauea (A124) | [![](images/insarmaps/hawaiikilauea_disp.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?startDataset=S1_asc_124_dispS1_20220105-20260327_N1928W15535_N1940W15535_N1940W15520_N1928W15520&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-25&maxScale=25&refPointLat=19.39904&refPointLon=-155.34711) | [![](images/insarmaps/hawaiikilauea_safe.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?startDataset=S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1928W15536_N1940W15536_N1940W15520_N1928W15520&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-25&maxScale=25&refPointLat=19.39904&refPointLon=-155.34711) | [![](images/insarmaps/hawaiikilauea_rerun1.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?startDataset=S1_asc_124_dolphin_100-13-25-3-6_20220105-20260327_N1928W15536_N1940W15536_N1940W15520_N1928W15520&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-25&maxScale=25&refPointLat=19.39904&refPointLon=-155.34711) |

## Velocity at the common reference point

Linear LOS velocity in cm/yr relative to the area's reference point (median of the 9 nearest pixels), median and in brackets 2nd to 98th percentile, from `scripts/velocity_common_reference.py`.

| Area, region | DISP-S1 | SAFE | SAFE-Rerun1 | MiaplPy | MintPy |
|---|---|---|---|---|---|
| Colima, Volcán de Colima summit | -1.2 (-2.4 to -0.6) | -0.7 (-2.0 to -0.2) | -0.1 (-1.3 to 0.5) | failed | failed |
| Colima, southern flanks | 0.1 (-1.4 to 1.1) | -0.4 (-1.7 to 0.6) | 0.3 (-0.4 to 1.1) | failed | failed |
| Colima, Nevado de Colima | -0.3 (-1.5 to 0.4) | -0.2 (-1.3 to 1.1) | -0.2 (-0.9 to 0.4) | failed | failed |
| Puna, whole area | 0.2 (-1.1 to 0.7) | 0.2 (-1.1 to 0.7) | 0.2 (-1.1 to 0.7) | 0.3 (-1.5 to 1.1) | -1.4 (-6.8 to 1.9) |
| Puna, fissure zone | 0.1 (-1.0 to 0.6) | 0.1 (-1.0 to 0.6) | 0.1 (-1.0 to 0.6) | 0.2 (-0.9 to 0.8) | -0.1 (-1.8 to 0.8) |
| Popocatépetl, west of crater | -0.3 (-1.6 to 0.4) | -0.5 (-2.0 to 0.0) | -0.3 (-1.4 to 0.2) | -0.1 (-1.2 to 0.9) | -0.3 (-1.5 to 0.6) |
| Popocatépetl, south-west of crater | -0.2 (-1.1 to 0.5) | -0.4 (-1.3 to 0.1) | -0.2 (-1.0 to 0.3) | -0.2 (-1.4 to 0.6) | -0.4 (-1.3 to 0.5) |
| Kīlauea, uplift north-west of caldera | 10.8 (3.0 to 18.2) | 12.1 (3.9 to 18.3) | 10.5 (3.7 to 16.4) | 13.5 (3.9 to 21.7) | 11.5 (2.8 to 21.4) |
| Kīlauea, south-east far field | -8.3 (-9.5 to -7.5) | -3.6 (-4.7 to -2.8) | -3.6 (-4.7 to -2.8) | 1.1 (0.0 to 1.9) | -8.1 (-9.5 to -7.3) |

The MintPy "whole area" covers a larger area than the other datasets.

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

## Rerun1: SAFE with the DISP-S1 settings

Full reruns from the SAFE download into new projects, so the first SAFE projects stay untouched. Unwrapping stays with whirlwind.

| Area | Changed against the first SAFE run |
|---|---|
| all | ministack 15 → 100, compressed SLCs 10 → 100 (`ALWAYS_FIRST`), timeseries correlation threshold 0.2 → 0, interpolation radius 71 → 150 |
| Colima | phase-linking window 6×12 → 8×16, network bandwidth 3 → 4, interpolation cor threshold 0.3 → 0.001, similarity threshold 0.25 → 0.4 |
| Puna | strides 1×4 → 3×6, interpolation cor threshold 0.3 → 0.01, similarity threshold 0.25 → 0.1 |
| Popocatépetl | interpolation cor threshold 0.3 → 0.05 (similarity threshold stays 0.25); `--dolphin-config disp-s1-downloaded` names the product `dolphinDispS1Downloaded`, so it does not replace the first SAFE dataset on insarmaps |
| Kīlauea | strides 1×4 → 3×6, interpolation cor threshold 0.3 → 0.01, similarity threshold 0.25 → 0.1 |

The commands add the DISP-S1 values of the table above to the first SAFE commands.

```
minsarIsce3App.bash 19.456:19.615,-103.666:-103.573 ColimaRerun1 --flight-dir asc --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331 --phase-linking.ministack-size 100 --phase-linking.max-num-compressed 100 --phase-linking.compressed-slc-plan ALWAYS_FIRST --timeseries-options.correlation-threshold 0.0 --unwrap-options.preprocess-options.max-radius 150 --half-window 8 16 --interferogram-network.max-bandwidth 4 --unwrap-options.preprocess-options.interpolation-cor-threshold 0.001 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.4
minsarIsce3App.bash 19.45:19.51,-154.915:-154.835 HawaiiPunaRerun1 --flight-dir asc --relative-orbit 124 --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331 --phase-linking.ministack-size 100 --phase-linking.max-num-compressed 100 --phase-linking.compressed-slc-plan ALWAYS_FIRST --timeseries-options.correlation-threshold 0.0 --unwrap-options.preprocess-options.max-radius 150 --stride 3 6 --unwrap-options.preprocess-options.interpolation-cor-threshold 0.01 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.1
minsarIsce3App.bash 18.985:19.054,-98.686:-98.58 PopoRerun1 --flight-dir desc --relative-orbit 143 --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331 --phase-linking.ministack-size 100 --phase-linking.max-num-compressed 100 --phase-linking.compressed-slc-plan ALWAYS_FIRST --timeseries-options.correlation-threshold 0.0 --unwrap-options.preprocess-options.max-radius 150 --dolphin-config disp-s1-downloaded --unwrap-options.preprocess-options.interpolation-cor-threshold 0.05 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.25
minsarIsce3App.bash 19.28:19.4,-155.355:-155.200 HawaiiKilaueaRerun1 --flight-dir asc --relative-orbit 124 --data-type safe --tropo-method no --start-date 20220101 --end-date 20260331 --phase-linking.ministack-size 100 --phase-linking.max-num-compressed 100 --phase-linking.compressed-slc-plan ALWAYS_FIRST --timeseries-options.correlation-threshold 0.0 --unwrap-options.preprocess-options.max-radius 150 --stride 3 6 --unwrap-options.preprocess-options.interpolation-cor-threshold 0.01 --unwrap-options.preprocess-options.interpolation-similarity-threshold 0.1
```

All four ran to the insarmaps upload, with every value of the table in their `dolphin_config.yaml`. Their images are in the third column of [DISP-S1 vs SAFE vs SAFE-Rerun1](#disp-s1-vs-safe-vs-safe-rerun1).

## MiaplPy and MintPy

| Area | MiaplPy | MintPy |
|---|---|---|
| Colima (A49) | failed (ESD) | failed (ESD) |
| Puna (A124) | [![](images/insarmaps/hawaiipuna_miaplpy.jpg)](http://149.165.153.50/start/19.4799/-154.8750/13.2?startDataset=S1_asc_124_miaplpy_7-24_20220105-20260327_N1944W15491_N1945W15482_N1952W15484_N1951W15493_Del4DS&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-4&maxScale=4&refPointLat=19.50942&refPointLon=-154.85089) | [![](images/insarmaps/hawaiipuna_mintpy.jpg)](http://149.165.153.50/start/19.4799/-154.8750/13.2?startDataset=S1_asc_124_mintpy_4-16_20220105-20260327_N1965W15517_N1965W15439_N1933W15439_N1933W15517&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-4&maxScale=4&refPointLat=19.50942&refPointLon=-154.85089) |
| Popocatépetl (D143) | [![](images/insarmaps/popo_miaplpy.jpg)](http://149.165.153.50/start/19.0195/-98.6330/13.1?startDataset=S1_desc_143_miaplpy_7-24_20220106-20260328_N1905W09857_N1907W09868_N1899W09870_N1897W09858_Del4DS&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-2.5&maxScale=2.5&refPointLat=19.04527&refPointLon=-98.62784) | [![](images/insarmaps/popo_mintpy.jpg)](http://149.165.153.50/start/19.0195/-98.6330/13.1?startDataset=S1_desc_143_mintpy_4-16_20220106-20260328_N1930W09947_N1930W09783_N1872W09783_N1872W09947&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-2.5&maxScale=2.5&refPointLat=19.04527&refPointLon=-98.62784) |
| Kīlauea (A124) | [![](images/insarmaps/hawaiikilauea_miaplpy.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?startDataset=S1_asc_124_miaplpy_7-24_20220105-20260327_N1925W15535_N1928W15519_N1943W15521_N1940W15537_Del4DS&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-25&maxScale=25&refPointLat=19.39904&refPointLon=-155.34711) | [![](images/insarmaps/hawaiikilauea_mintpy.jpg)](http://149.165.153.50/start/19.3400/-155.2775/12.2?startDataset=S1_asc_124_mintpy_4-16_20220105-20260327_N1946W15599_N1946W15507_N1896W15507_N1896W15599&flyToDatasetCenter=false&colorscale=velocity&autoColorScale=false&minScale=-25&maxScale=25&refPointLat=19.39904&refPointLon=-155.34711) |

## Detailed conclusions

**Kīlauea.** All methods show the same uplift north-west of the caldera (median 10.5 to 13.5 cm/yr relative to the reference). Away from it they differ: relative to the north-west reference, the south-east is at -8 cm/yr in DISP-S1 and MintPy, -3.6 cm/yr in SAFE and SAFE-Rerun1, and +1 cm/yr in MiaplPy, a gradient of up to 9 cm/yr across 10 km that the own reference points of the earlier images hid. SAFE (1×4 strides) leaves holes in the fastest-moving, least coherent part, where DISP-S1 (interpolation of low-coherence pixels, 3×6 strides) is continuous. MiaplPy covers the area with a dense DS field plus sparse points in the low-coherence north-east.

**Puna.** SAFE and DISP-S1 both show subsidence along the 2018 eruptive fissure zone and on the north-east lava flow. On the common ±4 cm/yr scale their rates are similar. SAFE, at 10×20 m, keeps more small patches in the vegetated west. MiaplPy shows the same fissure-zone subsidence but weaker.

**Popocatépetl.** SAFE and DISP-S1 agree: two subsidence areas west and south-west of the crater and a small uplift patch to the north-east, with similar rates on the common ±2.5 cm/yr scale. DISP-S1 masks more of the outer flanks and is noisier in the south. MiaplPy has much sparser coverage and does not resolve the two subsidence areas.

**Colima.** This is where SAFE and DISP-S1 differ most. DISP-S1 shows subsidence on the summit of Volcán de Colima (median -1.2, 2nd percentile -2.4 cm/yr), the first SAFE run weaker subsidence there (-0.7, -2.0 cm/yr) and a positive patch on the east flank of Nevado de Colima. Colima's DISP-S1 frame uses a larger phase-linking window (8×16), a wider network (bandwidth 4) and aggressive interpolation before unwrapping (cor threshold 0.001), so these settings are the first suspects. The elevation-correlated flank signals in both are likely tropospheric, as no correction was applied.

**SAFE vs DISP-S1 in general.** Two systematic differences apply to all areas. Gaps: SAFE leaves holes where coherence is low, while DISP-S1 interpolates low-coherence pixels before unwrapping (cor threshold 0.001-0.05 vs 0.3, radius 150 vs 71); the unwrapper itself (whirlwind vs SNAPHU) is not expected to matter. Phase linking: SAFE uses ministacks of 15 with up to 10 compressed SLCs, DISP-S1 a single ministack of 100. Hawaii was additionally processed at finer strides in SAFE (1×4 from the custom options), so pixel size differs there. DISP-S1 also removes the solid-earth tide; a tide residual is one candidate for the long-wavelength difference at Kīlauea.

**MiaplPy.** It agrees in pattern at Kīlauea and Puna but gives lower rates and sparser coverage at Popocatépetl. The Colima run failed in ISCE2 topsStack: ESD found no points above the 0.85 coherence threshold for the 4-month pair 20250905_20260115. A rerun needs `topsStack.esdCoherenceThreshold` lowered (e.g. 0.7) or `topsStack.coregistration geometry`.

**SAFE-Rerun1.** The DISP-S1 settings give SAFE the DISP-S1 coverage; the rates change little, except at Colima:
- **Puna:** nearly identical to DISP-S1 in coverage, fissure-zone subsidence and the subsidence patch in the north. The isolated patches in the vegetated west of the first SAFE run are gone, as in DISP-S1.
- **Kīlauea:** the holes of the first SAFE run in the uplift area are filled, except one gap at the fastest-moving part north of the frame centre, where DISP-S1 is continuous. Its far-field gradient is that of the first SAFE run (-3.6 cm/yr in the south-east), not that of DISP-S1 (-8.3 cm/yr).
- **Popocatépetl:** the two subsidence areas west and south-west of the crater are as in DISP-S1, the north-east uplift patch is weaker, and the outer flanks are masked even more than in DISP-S1.
- **Colima:** the summit subsidence is weaker than in DISP-S1 and in the first SAFE run (median -0.1 vs -1.2 and -0.7 cm/yr). The positive patch on the east flank of Nevado de Colima of the first SAFE run is gone; the lower southern flanks are near zero and partly masked.

**Open questions.**
- Why is the Colima summit subsidence weaker in SAFE-Rerun1 than in DISP-S1 and the first SAFE run? With a common reference point the remaining candidates are the inputs (COMPASS vs our CSLCs), the solid-earth tide and the ministack size (100 in Rerun1, 15 in SAFE).
- What causes the Kīlauea far-field gradient that DISP-S1 and MintPy share but SAFE, SAFE-Rerun1 and MiaplPy do not? Candidates: the solid-earth tide (removed in DISP-S1 only), a deramp or reference handling in the dolphin/MiaplPy HDF-EOS5 conversion.
- Is dolphin's interpolation before unwrapping (`unwrap_options.preprocess_options`) applied with whirlwind? The remaining gap at Kīlauea, where DISP-S1 with SNAPHU is continuous, suggests it may not be; check the unwrapped files of SAFE-Rerun1.
- The Colima SAFE run first produced a shorter time series (20220605-20251128); the rerun from `dolphin_wrapped` gave the full period. The cause was not investigated.
- DISP-S1 reports `output_reference_idx 4`; SAFE-Rerun1 leaves it at the default. This changes only the phase-linking output reference, not the time series after inversion.
