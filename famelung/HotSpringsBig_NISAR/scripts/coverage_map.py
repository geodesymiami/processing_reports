#!/usr/bin/env python3
"""Maps of the full ascending and descending frames with the AOI (images/map_frames.png)."""
import argparse
from pathlib import Path
import cartopy.crs as ccrs, cartopy.feature as cfeature
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patheffects import withStroke
import numpy as np
from scipy.ndimage import binary_fill_holes
ROOT = Path(__file__).resolve().parents[1]
AOI = (35.657, 36.125, -83.296, -82.510)
COLOR = {"A47": "#e6733c", "A119": "#d9a400", "D127": "#3b82c4", "D26": "#1b9e77"}
TOWNS = {"Newport": (35.967, -83.188), "Hot Springs": (35.893, -82.829), "Marshall": (35.797, -82.684), "Greeneville": (36.163, -82.831), "Asheville": (35.595, -82.551)}

def base(ax, extent):
    ax.set_extent(extent, ccrs.PlateCarree())
    ax.add_feature(cfeature.STATES.with_scale("50m"), edgecolor="gray", linewidth=.6)
    g = ax.gridlines(draw_labels=True, linewidth=.2, color="gray"); g.top_labels = g.right_labels = False; g.xlabel_style = g.ylabel_style = {"size": 7}
    s, n, w, e = AOI; ax.plot([w, e, e, w, w], [s, s, n, n, s], "k", lw=2)

def towns(ax):
    for t, (la, lo) in TOWNS.items(): ax.plot(lo, la, "k.", ms=6, zorder=6); ax.text(lo + .015, la + .008, t, fontsize=9, zorder=6, path_effects=[withStroke(linewidth=2.5, foreground="white")])

def main():
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  coverage_map.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    z = np.load(ROOT / "data/frame_coverage.npz"); lon, lat = z["lon"], z["lat"]
    fig, axes = plt.subplots(1, 2, figsize=(13, 6), subplot_kw=dict(projection=ccrs.PlateCarree()))
    for ax, title in zip(axes, ("Ascending", "Descending")):
        base(ax, (-86.8, -78.8, 32.8, 38.5)); ax.set_title(title, fontsize=13)
        for k in (k for k in z.files if f" {title[0]}" in k):
            frame, track = k.split(); mask = binary_fill_holes(z[k])
            ax.contourf(lon, lat, mask.astype(float), [.5, 1.5], colors=[COLOR[track]], alpha=.3)
            ax.contour(lon, lat, mask.astype(float), [.5], colors=COLOR[track], linewidths=1.6)
            la, lo = np.nonzero(mask); dx = -.5 if track in ("A47", "D127") else .5
            ax.text(lon[lo].mean() + dx, lat[la].mean(), f"{track} {frame}", ha="center", va="center", weight="bold", fontsize=11)
        ax.text(sum(AOI[2:]) / 2, sum(AOI[:2]) / 2, "AOI", ha="center", va="center", fontsize=9, weight="bold")
    fig.savefig(ROOT / "images/map_frames.png", dpi=110, bbox_inches="tight")

if __name__ == "__main__":
    main()
