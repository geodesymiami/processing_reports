#!/usr/bin/env python3
"""Compare the NISAR, DISP-S1 and Sentinel-1 MintPy results of Kilauea."""
import argparse
import glob
import os
from datetime import datetime

import h5py
import numpy as np
from pyproj import Transformer

GRID = 'HDFEOS/GRIDS/timeseries/'
REF = (19.3589, -155.3530)
START, END = '20260425', '20261121'
COMPONENTS = ('asc', 'desc', 'vert', 'horz')
PRODUCTS = {
    'NISAR': ('HawaiiKilaueaNisarA151/mintpy_gunw_202604-202612/*.he5', 'HawaiiKilaueaNisarD72/mintpy_gunw_202604-202612/*.he5', 'HawaiiKilauea/mintpy_gunw_202604-202612/*_{}_*.he5'),
    'DISP-S1': ('HawaiiKilauea2026DISPS1SenA124/S1_*.he5', 'HawaiiKilauea2026DISPS1SenD87/S1_*.he5', 'HawaiiKilauea2026DISPS1/mintpy/*_{}_*.he5'),
    'S1 MintPy': ('HawaiiKilauea2026SenA124/mintpy*/*.he5', 'HawaiiKilauea2026SenD87/mintpy*/*.he5', 'HawaiiKilauea2026/mintpy*/*_{}_*.he5'),
}
LAT = np.arange(19.399, 19.281, -0.0008)
LON = np.arange(-155.354, -155.201, 0.0008)
LON2, LAT2 = np.meshgrid(LON, LAT)
POINTS = {'Southwest of the caldera': (19.396, -155.302), 'South of the caldera': (19.372, -155.285), 'Southeast': (19.300, -155.215)}


def load(path):
    """Dates and displacement (cm) on the common grid, relative to the reference point."""
    with h5py.File(path) as h5:
        attr = h5.attrs
        y0, x0, dy, dx = (float(attr[k]) for k in ('Y_FIRST', 'X_FIRST', 'Y_STEP', 'X_STEP'))
        x, y = LON2, LAT2
        if abs(y0) > 90:
            x, y = Transformer.from_crs(4326, int(attr['EPSG']), always_xy=True).transform(LON2, LAT2)
        elif '_vert_' in path or '_horz_' in path:   # corner attributes wrong in products made before 2026-12-23 16:04
            y0, x0 = (float(h5[GRID + 'geometry/' + k][0, 0]) for k in ('latitude', 'longitude'))
        dates = [d.decode() for d in h5[GRID + 'observation/date'][:]]
        data = h5[GRID + 'observation/displacement']
        rows, cols = np.floor((y - y0) / dy).astype(int), np.floor((x - x0) / dx).astype(int)
        ok = (rows >= 0) & (rows < data.shape[1]) & (cols >= 0) & (cols < data.shape[2])
        r0, r1, c0, c1 = rows[ok].min(), rows[ok].max() + 1, cols[ok].min(), cols[ok].max() + 1
        block = data[:, r0:r1, c0:c1].astype('f4') * 100
        block[:, ~h5[GRID + 'quality/mask'][r0:r1, c0:c1].astype(bool)] = np.nan
    out = np.full((len(dates),) + LAT2.shape, np.nan, 'f4')
    out[:, ok] = block[:, rows[ok] - r0, cols[ok] - c0]
    near_ref = (abs(LAT2 - REF[0]) < .0021) & (abs(LON2 - REF[1]) < .0021)
    return dates, out - np.nanmedian(out[:, near_ref], axis=1)[:, None, None]


def velocity(dates, data):
    """Velocity (cm/yr) in the common period and scatter around it (cm)."""
    use = [i for i, d in enumerate(dates) if START <= d <= END]
    t = np.array([(datetime.strptime(dates[i], '%Y%m%d') - datetime(2026, 1, 1)).days / 365.25 for i in use])
    t -= t.mean()
    part = data[use]
    vel = np.tensordot(t, part, 1) / (t @ t)
    return vel, np.std(part - part.mean(0) - t[:, None, None] * vel, axis=0), len(use)


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog='Examples:\n  compare_kilauea.py\n  compare_kilauea.py --figure timeseries.png', formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--figure', help='time series figure to write')
    args = parser.parse_args()
    os.chdir(os.environ['SCRATCHDIR'])
    series, vel = {}, {}
    for name, (asc, desc, both) in PRODUCTS.items():
        for comp, pattern in zip(COMPONENTS, (asc, desc, both.format('vert'), both.format('horz'))):
            dates, data = series[name, comp] = load(glob.glob(pattern)[0])
            v, scatter, n = velocity(dates, data)
            vel[name, comp] = v
            print(f'{name:10s}{comp:5s} {dates[0]}-{dates[-1]} {len(dates)} dates ({n} common), valid {np.isfinite(v).mean():.0%}, velocity 5/50/95% {np.nanpercentile(v, [5, 50, 95]).round(1)}, scatter {np.nanmedian(scatter):.2f} cm')
    for area, inside in (('AOI', LAT2 < 90), ('south of 19.36', LAT2 < 19.36)):
        for comp in COMPONENTS:
            for a, b in (('DISP-S1', 'S1 MintPy'), ('NISAR', 'DISP-S1'), ('NISAR', 'S1 MintPy')):
                x, y = vel[a, comp], vel[b, comp]
                m = np.isfinite(x) & np.isfinite(y) & inside
                print(f'{area:15s}{comp:5s} {a} - {b}: r {np.corrcoef(x[m], y[m])[0, 1]:.2f}, median {np.median((x - y)[m]):+.1f}, std {(x - y)[m].std():.1f} cm/yr')
    colors = {'NISAR': '#eb6834', 'DISP-S1': '#2a78d6', 'S1 MintPy': '#0b0b0b'}
    if args.figure:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.dates as mdates
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(2, 3, figsize=(15, 7), sharex=True, constrained_layout=True)
    for col, (label, (lat, lon)) in enumerate(POINTS.items()):
        i, j = abs(LAT - lat).argmin(), abs(LON - lon).argmin()
        box = np.s_[max(i - 2, 0):i + 3, j - 2:j + 3]
        for row, comp in enumerate(('vert', 'horz')):
            print(label, comp, {k: float(np.nanmedian(vel[k, comp][box]).round(1)) for k in PRODUCTS})
            if not args.figure:
                continue
            ax = axes[row, col]
            for name in PRODUCTS:
                dates, data = series[name, comp]
                t = [datetime.strptime(d, '%Y%m%d') for d in dates]
                s = np.nanmedian(data[(slice(None),) + box], axis=(1, 2))
                ax.plot(t, s - np.nanmedian(s[:4]), '-o', ms=4, lw=1.5, color=colors[name], label=name)
            ax.set_title(f'{label} ({lat:.3f}, {lon:.3f})' if row == 0 else '', fontsize=11)
            ax.grid(color='#e1e0d9', lw=.6)
            ax.spines[['top', 'right']].set_visible(False)
            ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    if args.figure:
        axes[0, 0].set_ylabel('Vertical [cm], up positive')
        axes[1, 0].set_ylabel('Horizontal [cm], west positive')
        axes[0, 0].legend(frameon=False)
        fig.savefig(args.figure, dpi=110)


if __name__ == '__main__':
    main()
