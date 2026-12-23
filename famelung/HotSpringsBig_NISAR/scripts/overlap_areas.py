#!/usr/bin/env python3
"""Rank the ascending/descending frame pairs by common area x longest common period, and draw the first three (images/overlap_N.png)."""
import argparse
from datetime import datetime as T
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.dates as mdates
from matplotlib.colors import ListedColormap
import cartopy.crs as ccrs, cartopy.feature as cfeature
import numpy as np
from coverage_map import AOI, COLOR, ROOT
FILL = "#6a51a3"
SUMMER = {"F20 A47": "20251219-20261214", "F19 A47": "20260617-20261214", "F20 A119": "20260622-20261207", "F19 A119": "20260622-20261207",
          "F70 D127": "20260530-20261208", "F71 D127": "20260623-20261208", "F70 D26": "20260628-20261213", "F71 D26": "20260628-20261213"}
WINTER = {"F20 A119": "20251106-20260117", "F19 A119": "20251106-20260117", "F70 D127": "20251026-20260424", "F71 D127": "20251026-20260118",
          "F70 D26": "20251112-20251230", "F71 D26": "20251112-20251230"}

def periods(frame):
    """Periods linked by usable GUNWs."""
    return [tuple(T.strptime(d, "%Y%m%d") for d in p[frame].split("-")) for p in (WINTER, SUMMER) if frame in p]

def common(asc, desc):
    c = [(max(a[0], d[0]), min(a[1], d[1])) for a in periods(asc) for d in periods(desc)]
    return [(s, e) for s, e in c if s < e]

def rank(lon, lat, masks):
    cell = 111.0**2 * abs(lat[1] - lat[0]) * abs(lon[1] - lon[0]) * np.cos(np.radians(lat))[:, None]
    rows = []
    for a in (k for k in masks if " A" in k):
        for d in (k for k in masks if " D" in k):
            area, days = (cell * (masks[a] & masks[d])).sum(), [(e - s).days for s, e in common(a, d)]
            rows.append((area * max(days), area, days, a, d))
    return sorted(rows, reverse=True)

def draw(n, lon, lat, masks, area, asc, desc):
    name = lambda k: " ".join(reversed(k.split()))
    fig = plt.figure(figsize=(6, 7.2))
    ax = fig.add_axes([.09, .33, .88, .60], projection=ccrs.PlateCarree())
    ax.set_extent((-86.2, -79.2, 33.1, 38.2), ccrs.PlateCarree()); ax.set_aspect("auto")
    ax.add_feature(cfeature.STATES.with_scale("50m"), edgecolor="gray", linewidth=.6)
    g = ax.gridlines(draw_labels=True, linewidth=.2, color="gray"); g.top_labels = g.right_labels = False; g.xlabel_style = g.ylabel_style = {"size": 10}
    ax.pcolormesh(lon, lat, np.where(masks[asc] & masks[desc], 1, np.nan), cmap=ListedColormap([FILL]), alpha=.6, shading="nearest")
    for k, ls in ((asc, "-"), (desc, "--")): ax.contour(lon, lat, masks[k].astype(float), [.5], colors=COLOR[k[4:]], linewidths=2.2, linestyles=ls)
    s, no, w, e = AOI; ax.plot([w, e, e, w, w], [s, s, no, no, s], "k", lw=2)
    la, lo = np.nonzero(masks[asc] & masks[desc])
    ax.text(lon[lo].mean(), lat[la].mean() + .35, f"{round(area, -2):,.0f} km²", ha="center", va="center", fontsize=15, weight="bold", color="white")
    fig.text(.5, .955, f"{n}. {name(asc)} + {name(desc)}", ha="center", fontsize=17, weight="bold")
    bx = fig.add_axes([.17, .06, .80, .21])
    for y, k in ((1, asc), (0, desc)):
        for a, b in periods(k): bx.barh(y, b - a, left=a, height=.5, color=COLOR[k[4:]], zorder=2)
    for a, b in common(asc, desc):
        bx.axvspan(a, b, color=FILL, alpha=.25, lw=0, zorder=1)
        bx.text(a + (b - a) / 2, 1.42, f"{(b - a).days} days", ha="center", va="bottom", fontsize=12, weight="bold", color=FILL)
    bx.set_yticks([1, 0], [name(asc), name(desc)], fontsize=12); bx.set_ylim(-.4, 1.8)
    for t, k in zip(bx.get_yticklabels(), (asc, desc)): t.set_color(COLOR[k[4:]])
    bx.set_xlim(T(2025, 10, 15), T(2026, 12, 31)); bx.xaxis.set_major_locator(mdates.MonthLocator((1, 4, 7, 10))); bx.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    bx.tick_params(axis="x", labelsize=10); bx.spines[["top", "right"]].set_visible(False)
    fig.savefig(ROOT / f"images/overlap_{n}.png", dpi=150); plt.close(fig)

def main():
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  overlap_areas.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    z = np.load(ROOT / "data/frame_coverage.npz"); lon, lat = z["lon"], z["lat"]; masks = {k: z[k] for k in z.files if k not in ("lat", "lon")}
    for n, (score, area, days, asc, desc) in enumerate(rank(lon, lat, masks), 1):
        print(n, asc, desc, f"{area:.0f} km2, days {days}, {score / 1e6:.2f} million km2 days")
        if n <= 3: draw(n, lon, lat, masks, area, asc, desc)

if __name__ == "__main__":
    main()
