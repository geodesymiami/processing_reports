#!/usr/bin/env python3
"""Common area (zoom on the Hot Springs area) and common periods of the ascending/descending combinations (images/overlap_N.png)."""
import argparse, json
from datetime import datetime as T
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.dates as mdates
from matplotlib.patheffects import withStroke
from matplotlib.patches import Patch
import cartopy.crs as ccrs
import numpy as np
from coverage_map import AOI, ROOT, base, towns
ASC, DESC, ALPHA = "#f4a07a", "#7fb2e5", .6
COMMON = "#9f8fcb"
PERIODS = {"F20 A47": ["20251219-20261214"], "F20 A119": ["20251106-20260117", "20260622-20261207"], "F70 D127": ["20251026-20260424", "20260530-20261208"]}
PAIRS = [("F20 A47", "F70 D127"), ("F20 A119", "F70 D127")]

ROAD, RIVER = "#c62828", "#0b4f9e"
# label: lon, lat
LABELS = {"I-40": (-83.06, 35.80), "I-26": (-82.56, 35.90), "I-81": (-83.10, 36.19),
          "French Broad": (-82.98, 35.945), "Pigeon": (-83.235, 35.87), "Nolichucky": (-82.95, 36.12)}

def roads_rivers(ax):
    for name, parts in json.loads((ROOT / "data/map_lines.json").read_text()).items():
        road = name.startswith("I-")
        for p in parts: ax.plot(*zip(*p), color=ROAD if road else RIVER, lw=1.6 if road else 1.3, zorder=3)
    for name, (lo, la) in LABELS.items():
        ax.text(lo, la, name, color=ROAD if name.startswith("I-") else RIVER, fontsize=8.5, ha="center", va="center", weight="bold" if name.startswith("I-") else "normal",
                style="normal" if name.startswith("I-") else "italic", zorder=5, path_effects=[withStroke(linewidth=2.5, foreground="white")])

def periods(frame):
    return [tuple(T.strptime(d, "%Y%m%d") for d in p.split("-")) for p in PERIODS[frame]]

def draw(n, lon, lat, masks, asc, desc):
    name = lambda k: k.split()[1]
    s, no, w, e = AOI; box = ((lat > s) & (lat < no))[:, None] & ((lon > w) & (lon < e))[None]
    both = masks[asc] & masks[desc] & box
    area = 111.0**2 * abs(lat[1] - lat[0]) * abs(lon[1] - lon[0]) * (np.cos(np.radians(lat))[:, None] * both).sum()
    share = 100 * both.sum() / box.sum()
    fig = plt.figure(figsize=(13, 4.2))
    ax = fig.add_axes([.04, .08, .44, .84], projection=ccrs.PlateCarree())
    base(ax, (-83.45, -82.35, 35.55, 36.23)); towns(ax)
    for k, c in ((asc, ASC), (desc, DESC)): ax.contourf(lon, lat, masks[k].astype(float), [.5, 1.5], colors=[c], alpha=ALPHA)
    ax.contourf(lon, lat, (masks[asc] & masks[desc]).astype(float), [.5, 1.5], colors=[COMMON])
    roads_rivers(ax)
    ax.legend(handles=[Patch(color=c, alpha=ALPHA, label=name(k)) for k, c in ((asc, ASC), (desc, DESC))] + [Patch(color=COMMON, label="both")], loc="lower left", ncol=3, fontsize=9, columnspacing=1)
    ax.set_title(f"{round(area, -1):,.0f} km², {share:.0f}% of the AOI", fontsize=12)
    bx = fig.add_axes([.58, .2, .40, .55])
    for y, k, c in ((1, asc, ASC), (0, desc, DESC)):
        for a, b in periods(k): bx.barh(y, b - a, left=a, height=.5, color=c, alpha=ALPHA, zorder=2)
    common = [(max(a[0], d[0]), min(a[1], d[1])) for a in periods(asc) for d in periods(desc)]
    for a, b in (c for c in common if c[0] < c[1]):
        bx.axvspan(a, b, color=COMMON, alpha=.3, lw=0, zorder=1)
        bx.text(a + (b - a) / 2, 1.42, f"{(b - a).days} days", ha="center", va="bottom", fontsize=12, weight="bold")
        print(n, name(asc), name(desc), f"{area:.0f} km2, {share:.0f}%", a.date(), b.date(), (b - a).days)
    bx.set_yticks([1, 0], [name(asc), name(desc)], fontsize=12); bx.set_ylim(-.4, 1.8)
    bx.set_xlim(T(2025, 10, 15), T(2026, 12, 31)); bx.xaxis.set_major_locator(mdates.MonthLocator((1, 4, 7, 10))); bx.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    bx.spines[["top", "right"]].set_visible(False); bx.set_title("Common periods", fontsize=12)
    fig.savefig(ROOT / f"images/overlap_{n}.png", dpi=110); plt.close(fig)

def main():
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  overlap_areas.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    z = np.load(ROOT / "data/frame_coverage.npz"); lon, lat = z["lon"], z["lat"]; masks = {k: z[k] for k in z.files if k not in ("lat", "lon")}
    for n, pair in enumerate(PAIRS, 1): draw(n, lon, lat, masks, *pair)

if __name__ == "__main__":
    main()
