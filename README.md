# Processing reports

Reports on InSAR processing tests: parameter studies, method comparisons and their results. One directory per person, one subdirectory per report.

| Report | Author | Topic | Date |
|---|---|---|---|
| [TamboraSenA83_sarvey](famelung/TamboraSenA83_sarvey/README.md) | famelung | SARvey parameter tests, Sentinel-1 ascending track 83, Tambora (areas `small` and `large`) | 2026-12-08 |
| [minsar_aoi_tests](famelung/minsar_aoi_tests/README.md) | famelung | `minsar.aoi` tests: Alcedo S1 track 128, NCalif ALOS-2 track 170, Stage1 Galapagos | 2026-12-11 |
| [DISP-SAFE_comparison](famelung/DISP-SAFE_comparison/README.md) | famelung | DISP-S1 vs minsarIsce3App SAFE vs MiaplPy, dolphin parameter differences: Colima, Puna, Popocatépetl, Kīlauea (2022-2026) | 2026-12-15 |
| [Landslides_NorthernCalifornia](famelung/Landslides_NorthernCalifornia/README.md) | famelung | Northern California landslides: Boulder Creek and Graham (ALOS-2 D169 vs NISAR D71/A135), ALOS-2 D169/D170 MintPy frames, Osborne Road and Paskenta slides, NISAR D143 Mendocino National Forest | 2026-12-21 |
| [NISAR_GSLC_COVERAGE](famelung/NISAR_GSLC_COVERAGE/README.md) | famelung | NISAR GSLC frames per region colored by number of acquisition dates (interactive maps, updated every 12 days) | 2026-12-19 |
| [BoulderCreekSmallSlide_miaplpy_sweep](famelung/BoulderCreekSmallSlide_miaplpy_sweep/README.md) | famelung | MiaplPy ministack size (10, 20, 30) and window sweep, ALOS-2 D169, Boulder Creek slide | 2026-12-20 |
| [BoulderCreekSmallSlide_ministack_size](famelung/BoulderCreekSmallSlide_ministack_size/README.md) | famelung | Effect of the MiaplPy ministack size (10, 20, 30) at windows 25 x 7, 51 x 9, 77 x 11, with step timings, ALOS-2 D169, Boulder Creek slide | 2026-12-20 |
| [Appalachia_landslides](famelung/Appalachia_landslides/README.md) | famelung | Appalachia landslides: Hot Springs West and East, NISAR A47 vvfine (5 m) `--stack` children of the frame 20 run, parent ionosphere correction | 2026-12-21 |

## Layout

```
processing_reports/
├── README.md                  this index (add one row per report)
├── bin/                       tools shared by all reports
│   └── insarmaps_screenshot.py
└── <person>/                  famelung, giacomo, emirhan
    └── <Project>_<method>/    one report
        ├── README.md          the report
        ├── images/insarmaps/  insarmaps screenshots, <tag>.jpg
        ├── images/velocity/   processor velocity plots, <tag>.jpg
        ├── configs/           config files of every run
        └── scripts/           scripts used to run, analyze and make the images
```

Image names use the run tag, the same suffix as the insarmaps dataset and the config file.

## Insarmaps screenshots

`bin/insarmaps_screenshot.py` renders insarmaps in headless Chromium (playwright). Setup, once:

```
python -m venv $SCRATCHDIR/pw_venv
$SCRATCHDIR/pw_venv/bin/pip install playwright
PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers $SCRATCHDIR/pw_venv/bin/playwright install chromium
```

Use:

```
PLAYWRIGHT_BROWSERS_PATH=$SCRATCHDIR/pw_browsers $SCRATCHDIR/pw_venv/bin/python bin/insarmaps_screenshot.py 'URL' out.jpg
```

Fix the color scale in the URL so images can be compared: `&autoColorScale=false&minScale=-3&maxScale=3`. Use `flyToDatasetCenter=false` and the same `/start/<lat>/<lon>/<zoom>` for every image of one area.

On a Mac without playwright, open the same URL in a browser and save a screenshot under the same name.
