# Processing reports

Reports on InSAR processing: landslide and volcano studies, NISAR data coverage, and processing tests. One directory per person, one subdirectory per report.

## Landslides

| Report | Topic | Date |
|---|---|---|
| [Landslides_NorthernCalifornia](famelung/Landslides_NorthernCalifornia/README.md) | Northern California landslides: Boulder Creek and Graham (ALOS-2 D169 vs NISAR D71/A135), ALOS-2 D169/D170 MintPy frames, NISAR D143 Mendocino National Forest and the ascending frames (A135) to combine with it | 2026-12-23 |
| [Appalachia_landslides](famelung/Appalachia_landslides/README.md) | Appalachia landslides: Hot Springs West and East, NISAR A47 vvfine (5 m) `--stack` children of the frame 20 run, parent ionosphere correction; Pigeon River Gorge vvfine on A47 and D127; MintPy (GUNW) of 8 whole frames A47, A119, D127, D26, without and with ionosphere correction | 2026-12-22 |
| [HotSpringsBig_NISAR](famelung/HotSpringsBig_NISAR/README.md) | Hot Springs area at 15 m on NISAR A47, A119 and D127: data with effective ionospheric correction, and the combinations for horizontal and vertical | 2026-12-23 |

## Volcanoes

| Report | Topic | Date |
|---|---|---|
| [HawaiiKilauea_NISAR_DISPS1_MintPy](famelung/HawaiiKilauea_NISAR_DISPS1_MintPy/README.md) | Kīlauea summit area, April to December 2026: vertical and horizontal from NISAR (MintPy), DISP-S1 and Sentinel-1 MintPy, and how they compare | 2026-12-23 |
| [TamboraSenA83_sarvey](famelung/TamboraSenA83_sarvey/README.md) | SARvey parameter tests, Sentinel-1 ascending track 83, Tambora (areas `small` and `large`) | 2026-12-08 |

## NISAR coverage

| Report | Topic | Date |
|---|---|---|
| [NISAR_GSLC_COVERAGE](famelung/NISAR_GSLC_COVERAGE/README.md) | NISAR GSLC frames per region colored by number of acquisition dates (interactive maps, updated every 12 days) | 2026-12-19 |

## Processing tests

| Report | Topic | Date |
|---|---|---|
| [DISP-SAFE_comparison](famelung/DISP-SAFE_comparison/README.md) | DISP-S1 vs minsarIsce3App SAFE vs MiaplPy, dolphin parameter differences and SAFE rerun with the DISP-S1 settings: Colima, Puna, Popocatépetl, Kīlauea (2022-2026) | 2026-12-21 |
| [minsar_aoi_tests](famelung/minsar_aoi_tests/README.md) | `minsar.aoi` tests: Alcedo S1 track 128, NCalif ALOS-2 track 170, Stage1 Galapagos | 2026-12-11 |

### Alos2 Sweeps

| Report | Topic | Date |
|---|---|---|
| [MiaplPy window size](famelung/BoulderCreekSmallSlide_miaplpy_sweep/README.md) | MiaplPy ministack size (10, 20, 30) and window sweep, ALOS-2 D169, Boulder Creek slide | 2026-12-20 |
| [MiaplPy ministack size](famelung/BoulderCreekSmallSlide_ministack_size/README.md) | Effect of the MiaplPy ministack size (10, 20, 30) at windows 25 x 7, 51 x 9, 77 x 11, with step timings, ALOS-2 D169, Boulder Creek slide | 2026-12-20 |
