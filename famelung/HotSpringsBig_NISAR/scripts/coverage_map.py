#!/usr/bin/env python3
"""Maps of the frame boundaries and of the ascending/descending combinations per period (images/map_*.png)."""
import argparse
from pathlib import Path
import cartopy.crs as ccrs, cartopy.feature as cfeature
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
AOI = (35.657, 36.125, -83.296, -82.510)
COLOR = {"A47": "#c0392b", "A119": "#e08214", "D127": "#2166ac", "D26": "#1b9e77"}
# combinations, longest first: ascending track, descending track, fill
COMBOS = [("A47", "D127", "#6a51a3"), ("A119", "D127", "#fdae61"), ("A119", "D26", "#a6d96a"), ("A47", "D26", "#9ecae1")]
# frames with usable GUNWs and common period of each combination
PERIODS = {
    "Winter 2025/26": ({"F20 A47", "F20 A119", "F19 A119", "F70 D127", "F71 D127", "F70 D26", "F71 D26"},
        ["2025-12-19 to 2026-04-24", "2025-11-06 to 2026-01-17", "2025-11-12 to 2025-12-30", "2025-12-19 to 2025-12-30"]),
    "June to December 2026": (None, ["2026-05-30 to 2026-12-08 (A47 F19: from 06-17)", "2026-06-22 to 2026-12-07", "2026-06-28 to 2026-12-07", "2026-06-28 to 2026-12-13"])}
# the combinations used: title, ascending frame, descending frame, period
USED = [("1. Winter", "F20 A47", "F70 D127", "2025-12-19 to 2026-04-24"), ("2. Summer to autumn, whole area", "F20 A119", "F70 D127", "2026-06-22 to 2026-12-08"),
        ("3. Summer to autumn, north", "F20 A47", "F70 D127", "2026-05-30 to 2026-12-08")]
TOWNS = {"Newport": (35.967, -83.188), "Hot Springs": (35.893, -82.829), "Marshall": (35.797, -82.684), "Greeneville": (36.163, -82.831), "Asheville": (35.595, -82.551), "Knoxville": (35.961, -83.921)}

def outline(ax, lon, lat, masks, labels):
    for name, mask in masks.items():
        frame, track = name.split()
        ax.contour(lon, lat, mask.astype(float), [.5], colors=COLOR[track], linewidths=1.6, linestyles="-" if track[0] == "A" else "--")
        if labels:
            la, lo = np.nonzero(mask)
            dx, dy = {"A47": (-.75, .55), "A119": (.75, .55), "D127": (-.75, -.5), "D26": (.75, -.5)}[track]
            ax.text(lon[lo].mean() + dx, lat[la].mean() + dy, f"{track} {frame}", color=COLOR[track], ha="center", weight="bold", fontsize=9)

def base(ax, extent):
    ax.set_extent(extent, ccrs.PlateCarree())
    ax.add_feature(cfeature.STATES.with_scale("50m"), edgecolor="gray", linewidth=.6)
    g = ax.gridlines(draw_labels=True, linewidth=.2, color="gray"); g.top_labels = g.right_labels = False; g.xlabel_style = g.ylabel_style = {"size": 7}
    s, n, w, e = AOI; ax.plot([w, e, e, w, w], [s, s, n, n, s], "k", lw=2)

def combos(ax, lon, lat, masks, period):
    frames, dates = PERIODS[period]
    if frames: masks = {k: m for k, m in masks.items() if k in frames}
    union = lambda t: np.logical_or.reduce([m for k, m in masks.items() if k.endswith(" " + t)])
    code = np.full((lat.size, lon.size), np.nan)
    for i in reversed(range(len(COMBOS))): code[union(COMBOS[i][0]) & union(COMBOS[i][1])] = i
    ax.pcolormesh(lon, lat, code, cmap=ListedColormap([c[2] for c in COMBOS]), vmin=-.5, vmax=3.5, alpha=.75, shading="nearest")
    outline(ax, lon, lat, masks, False); ax.set_title(period, fontsize=11)
    w, e, s, n = ax.get_extent(ccrs.PlateCarree()); shown = code[(lat > s) & (lat < n)][:, (lon > w) & (lon < e)]
    return [Patch(color=c, alpha=.75, label=f"{a} + {d}: {t}") for (a, d, c), t, i in zip(COMBOS, dates, range(4)) if (shown == i).any()]

def towns(ax):
    for t, (la, lo) in TOWNS.items():
        if -83.5 < lo < -82.3 and 35.52 < la < 36.25: ax.plot(lo, la, "k.", ms=5); ax.text(lo + .015, la + .008, t, fontsize=9)

def used(lon, lat, masks):
    fig, axes = plt.subplots(1, 3, figsize=(20, 5.5), subplot_kw=dict(projection=ccrs.PlateCarree()))
    s, n, w, e = AOI; box = ((lat > s) & (lat < n))[:, None] & ((lon > w) & (lon < e))[None]
    for ax, (title, asc, desc, period) in zip(axes, USED):
        both = masks[asc] & masks[desc] & box; base(ax, (-83.55, -82.25, 35.5, 36.28)); towns(ax)
        ax.pcolormesh(lon, lat, np.where(both, 1, np.nan), cmap=ListedColormap([next(c for a, d, c in COMBOS if a == asc[4:] and d == desc[4:])]), alpha=.7, shading="nearest")
        outline(ax, lon, lat, {k: masks[k] for k in (asc, desc)}, False)
        ax.set_title(f"{title}: {round(100 * both.sum() / box.sum())}%\n{period}", fontsize=11)
        ax.legend(handles=[Line2D([], [], color=COLOR[k[4:]], ls="-" if k[4] == "A" else "--", label=f"{k[4:]} {k[:3]}") for k in (asc, desc)], loc="upper center", bbox_to_anchor=(.5, -.07), ncol=2, fontsize=9, frameon=False)
    fig.savefig(ROOT / "images/map_combinations.png", dpi=90, bbox_inches="tight")

def main():
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  coverage_map.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    z = np.load(ROOT / "data/frame_coverage.npz"); lon, lat = z["lon"], z["lat"]; masks = {k: z[k] for k in z.files if k not in ("lat", "lon")}
    used(lon, lat, masks)
    pc = dict(projection=ccrs.PlateCarree())
    fig, axes = plt.subplots(1, 3, figsize=(18, 7), subplot_kw=pc)
    for ax in axes: base(ax, (-86.2, -79.2, 33.1, 38.2))
    outline(axes[0], lon, lat, masks, True); axes[0].set_title("Frames", fontsize=11)
    axes[0].legend(handles=[Line2D([], [], color=c, ls="-" if t[0] == "A" else "--", label=f"{t} ({'ascending' if t[0] == 'A' else 'descending'})") for t, c in COLOR.items()] + [Line2D([], [], color="k", lw=2, label="Hot Springs area")], loc="upper center", bbox_to_anchor=(.5, -.07), ncol=2, fontsize=9, frameon=False)
    for ax, p in zip(axes[1:], PERIODS): ax.legend(handles=combos(ax, lon, lat, masks, p), loc="upper center", bbox_to_anchor=(.5, -.07), fontsize=9, frameon=False)
    fig.savefig(ROOT / "images/map_frames.png", dpi=100, bbox_inches="tight")
    fig, axes = plt.subplots(1, 2, figsize=(15, 6), subplot_kw=pc)
    for ax, p in zip(axes, PERIODS):
        base(ax, (-83.55, -82.25, 35.5, 36.28)); h = combos(ax, lon, lat, masks, p)
        towns(ax)
        ax.legend(handles=h, loc="upper center", bbox_to_anchor=(.5, -.07), fontsize=9, frameon=False)
    fig.savefig(ROOT / "images/map_hotsprings.png", dpi=100, bbox_inches="tight")

if __name__ == "__main__":
    main()
