#!/usr/bin/env python3
"""Compare the MiaplPy runs of the BoulderCreekSmallSlide sweep: coverage, temporal coherence, velocity and noise.

usage: sweep_stats.py [-h] RUN [RUN ...]

Pixels kept are those of the MiaplPy mask (temporal coherence >= minTempCoh), as a share of the land pixels; temporal
coherence is averaged over all land pixels. RUN is <ministack>-<azimuthWindow>-<rangeWindow>, e.g. 10-25-7. All velocities are relative to the same reference
point (REF_LAT, REF_LON); differences are to the first RUN, on the pixels both runs keep.

Examples:
  sweep_stats.py 10-25-7 20-25-7 30-25-7
"""
import datetime as dt
import glob
import sys

import h5py
import numpy as np

PROJECT = "/scratch/05861/tg851601/BoulderCreekSmallSlideAlos2D169"
REF_LAT, REF_LON = 40.04187, -123.50831  # temporal coherence >= 0.95 in every run


def he5_file(run):
    files = [f for f in glob.glob(f"{PROJECT}/miaplpy_{run}_*/network_*/ALOS2_*.he5") if not f.endswith(("DS.he5", "PS.he5"))]
    return files[0]


def load(run):
    with h5py.File(he5_file(run)) as h:
        a = h.attrs
        g = h["HDFEOS/GRIDS/timeseries"]
        dates = [dt.datetime.strptime(x.decode(), "%Y%m%d") for x in g["observation/date"][:]]
        t = np.array([(x - dates[0]).days / 365.25 for x in dates])
        mask = g["quality/mask"][:]
        g_names = list(g["geometry"])
        water = g["geometry/waterMask"][:] if "waterMask" in g_names else None
        coh = g["quality/temporalCoherence"][:]
        y0, x0 = float(a["Y_FIRST"]), float(a["X_FIRST"])
        ry = int(round((REF_LAT - y0) / float(a["Y_STEP"])))
        rx = int(round((REF_LON - x0) / float(a["X_STEP"])))
        disp = g["observation/displacement"][:]
    disp = disp - disp[:, ry:ry + 1, rx:rx + 1]
    area = np.isfinite(disp).all(0)
    if "waterMask" in g_names:
        area &= water
    ok = mask & area
    d = disp[:, ok]
    fit = np.polyfit(t, d, 1)
    resid = d - (np.outer(t, fit[0]) + fit[1])
    vel = np.full(mask.shape, np.nan, np.float32)
    vel[ok] = fit[0] * 100
    noise = np.full(mask.shape, np.nan, np.float32)
    noise[ok] = resid.std(0) * 1000
    return dict(vel=vel, noise=noise, coh=coh, ok=ok, area=area, ndates=len(t))


def main(runs):
    base = None
    print("run | dates | pixels kept (of land) | mean temp. coh. | temp. coh. > 0.7 | velocity cm/yr p2 / p50 / p98 | pixels < -3 cm/yr | residual mm (median) | RMS diff to first cm/yr")
    for run in runs:
        r = load(run)
        v = r["vel"][r["ok"]]
        line = (f"{run} | {r['ndates']} | {r['ok'].sum() / r['area'].sum():.1%} | {np.nanmean(r['coh'][r['area']]):.2f} | "
                f"{(r['coh'] > 0.7)[r['area']].mean():.1%} | {np.percentile(v, 2):.1f} / {np.percentile(v, 50):.1f} / "
                f"{np.percentile(v, 98):.1f} | {(v < -3).sum()} | {np.nanmedian(r['noise']):.1f}")
        if base is None:
            base = r
            line += " | -"
        else:
            both = base["ok"] & r["ok"]
            diff = r["vel"][both] - base["vel"][both]
            line += f" | {np.sqrt(np.mean(diff ** 2)):.2f}"
        print(line, flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        sys.exit(0)
    main(sys.argv[1:])
