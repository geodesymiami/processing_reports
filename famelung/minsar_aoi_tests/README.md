# minsar.aoi tests, 2026-12-11

`minsar.aoi` (the AOI) selects what is downloaded and processed, never crops. `mintpy.subset.lalo` crops MintPy. `miaplpy.subset.lalo` is the MiaplPy area.

## Summary

| Command | Downloaded / ISCE | MintPy | MiaplPy |
|---|---|---|---|
| `minsarApp.bash CALDERA qaoi1Alcedo ...` | bursts touching caldera | those bursts | caldera |
| `minsarApp.bash ISABELA qaoi2Alcedo ... --miaplpy.subset.lalo CALDERA` | bursts touching Isabela | those bursts | caldera |
| `minsarApp.bash ISABELA qaoi3Alcedo ... --mintpy.subset.lalo VOLCANO --miaplpy.subset.lalo CALDERA` | bursts touching Isabela | volcano | caldera |
| `minsarApp.bash BOULDER qaoi9NCalif2800 --platform ALOS2 --frame 2800 --all-swaths ...` | whole frame | whole frame | |

All runs gave the expected extents. qaoi4 (MintPy box outside the AOI) stopped as intended.

Boxes: CALDERA `-0.464:-0.381,-91.165:-91.081`, VOLCANO `-0.60:-0.25,-91.30:-90.95`, ISABELA `-1.03:0.15,-91.65:-90.9`, BOULDER `39.99:40.13,-123.59:-123.41`.

Same dates and area give the same insarmaps dataset name; the last ingest wins. So one image stands for several runs.

## Sentinel-1 AlcedoSenD128, 20181001-20181115

**qaoi1**: MintPy on all bursts touching the caldera. qaoi5 (template with only `miaplpy.subset.lalo = CALDERA`) is identical.

```bash
minsarApp.bash -0.464:-0.381,-91.165:-91.081 qaoi1Alcedo --flight-dir desc --asf.relativeOrbit 128 --start-date 20181001 --end-date 20181115 --mintpy --miaplpy
```
```bash
minsarApp.bash $TE/qaoi5AlcedoSenD128.template --mintpy --miaplpy
```

![](images/insarmaps/alcedo2018_mintpy_caldera_aoi.jpg)

**MiaplPy caldera** (qaoi1, 2, 3, 5, 6):

![](images/insarmaps/alcedo2018_miaplpy_caldera.jpg)

**qaoi2**: AOI = Isabela, MintPy on all its bursts.

```bash
minsarApp.bash -1.03:0.15,-91.65:-90.9 qaoi2Alcedo --flight-dir desc --asf.relativeOrbit 128 --start-date 20181001 --end-date 20181115 --miaplpy.subset.lalo -0.464:-0.381,-91.165:-91.081 --mintpy --miaplpy
```

![](images/insarmaps/alcedo2018_mintpy_isabela_aoi.jpg)

**qaoi3**: same as qaoi2, MintPy cropped to the volcano. qaoi6 (template with `mintpy.subset.lalo = VOLCANO`, `miaplpy.subset.lalo = CALDERA`) is identical.

```bash
minsarApp.bash -1.03:0.15,-91.65:-90.9 qaoi3Alcedo --flight-dir desc --asf.relativeOrbit 128 --start-date 20181001 --end-date 20181115 --mintpy.subset.lalo -0.60:-0.25,-91.30:-90.95 --miaplpy.subset.lalo -0.464:-0.381,-91.165:-91.081 --mintpy --miaplpy
```
```bash
minsarApp.bash $TE/qaoi6AlcedoSenD128.template --mintpy --miaplpy
```

![](images/insarmaps/alcedo2018_mintpy_volcano_subset.jpg)

**qaoi4**: stops with `mintpy.subset.lalo is not inside minsar.aoi`.

```bash
minsarApp.bash -0.464:-0.381,-91.165:-91.081 qaoi4Alcedo --flight-dir desc --asf.relativeOrbit 128 --start-date 20181001 --end-date 20181115 --mintpy.subset.lalo -0.60:-0.25,-91.30:-90.95
```

## ALOS-2 NCalif2800Alos2D170, 4 dates 20181008-20181217

**qaoi7**: the AOI touches swath 3 only; full frame length.

```bash
minsarApp.bash 39.99:40.13,-123.59:-123.41 qaoi7NCalif2800 --platform ALOS2 --flight-dir desc --asf.relativeOrbit 170 --frame 2800 --start-date 20181001 --end-date 20181220 --mintpy
```

![](images/insarmaps/ncalif_mintpy_one_swath.jpg)

**qaoi8**: same as qaoi7, MintPy cropped to the AOI.

```bash
minsarApp.bash 39.99:40.13,-123.59:-123.41 qaoi8NCalif2800 --platform ALOS2 --flight-dir desc --asf.relativeOrbit 170 --frame 2800 --start-date 20181001 --end-date 20181220 --mintpy.subset.lalo 39.99:40.13,-123.59:-123.41 --mintpy
```

![](images/insarmaps/ncalif_mintpy_subset.jpg)

**qaoi9**: same as qaoi7 with `--all-swaths`: whole frame.

```bash
minsarApp.bash 39.99:40.13,-123.59:-123.41 qaoi9NCalif2800 --platform ALOS2 --flight-dir desc --asf.relativeOrbit 170 --frame 2800 --start-date 20181001 --end-date 20181220 --all-swaths --mintpy
```

![](images/insarmaps/ncalif_mintpy_all_swaths.jpg)

## Stage1: Galapagos stack, MiaplPy areas on it

**qqGalapagos**: AOI = Isabela. Product ends 20260807, although `--end-date 20261025`.

```bash
minsarApp.bash -1.03:0.15,-91.65:-90.9 qqGalapagos --flight-dir desc --asf.relativeOrbit 128 --download-method slc --start-date 20260415 --end-date 20261025
```

![](images/insarmaps/qqGalapagos_mintpy.jpg)

**qqAlcedo**: MiaplPy on the qqGalapagos stack, no own download or ISCE.

```bash
minsarApp.bash -0.464:-0.381,-91.165:-91.081 qqAlcedo --flight-dir desc --asf.relativeOrbit 128 --stack qqGalapagosSenD128 --no-mintpy --miaplpy --end-date 20261025
```

![](images/insarmaps/qqAlcedo_miaplpy.jpg)

**qqCerroAzul**: same as qqAlcedo for Cerro Azul.

```bash
minsarApp.bash -0.953:-0.9,-91.42:-91.386 qqCerroAzul --flight-dir desc --asf.relativeOrbit 128 --stack qqGalapagosSenD128 --no-mintpy --miaplpy --end-date 20261025
```

![](images/insarmaps/qqCerroAzul_miaplpy.jpg)
