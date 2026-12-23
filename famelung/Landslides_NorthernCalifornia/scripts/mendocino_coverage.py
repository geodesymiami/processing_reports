#!/usr/bin/env python3
"""NISAR frames, image dates and GUNW-linked periods over the Mendocino National Forest AOIs (images/mendocino_*.png)."""
import argparse
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import asf_search as asf
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from shapely.geometry import Point, box, shape

IMAGES = Path(__file__).resolve().parents[1] / "images"
AOIS = {"North": (39.55, 39.917, -123.243, -122.512), "South": (39.123, 39.55, -123.243, -122.512)}
# track, frame, color
FRAMES = [(135, 21, "#c0392b"), (135, 22, "#e08214"), (143, 69, "#2166ac")]
SLIDES = {"Black Butte": (39.7525, -122.9576), "Plaskett": (39.7553, -122.8239), "Blue Slides": (39.3259, -122.7669),
          "Sheet Iron": (39.4673, -122.6988), "Lake Pillsbury": (39.4344, -122.9966)}


def name(track, frame):
    return f"{'A' if track == 135 else 'D'}{track} F{frame}"


def query(job):
    track, frame, level = job
    return asf.search(dataset="NISAR", processingLevel=level, relativeOrbit=track, frame=frame, start="2025-09-01")


def periods(dates, pairs):
    """Groups of dates linked by GUNW pairs."""
    parent = {day: day for day in dates}

    def root(day):
        while parent.setdefault(day, day) != day:
            day = parent[day]
        return day

    for first, second in pairs:
        parent[root(second)] = root(first)
    groups = {}
    for day in sorted(parent):
        groups.setdefault(root(day), []).append(day)
    return list(groups.values())


def main():
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  mendocino_coverage.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    with ThreadPoolExecutor(5) as pool:
        found = dict(zip([(t, f, lv) for t, f, _ in FRAMES for lv in ("GSLC", "GUNW")], pool.map(query, [(t, f, lv) for t, f, _ in FRAMES for lv in ("GSLC", "GUNW")])))
    days = lambda product: re.findall(r"_(\d{8})T", product.properties["sceneName"])
    day = lambda text: datetime.strptime(text, "%Y%m%d")

    fig, ax = plt.subplots(figsize=(12, 2.4))
    outlines = {}
    for row, (track, frame, _) in enumerate(FRAMES):
        gslc = found[track, frame, "GSLC"]
        dates = sorted({days(p)[0] for p in gslc})
        pairs = sorted({(d[0], d[2]) for d in map(days, found[track, frame, "GUNW"])})
        shapes = [shape(p.geometry) for p in gslc]
        # products of a few dates are cut short; the one of median area stands for the frame
        outlines[track, frame] = sorted(shapes, key=lambda g: g.area)[len(shapes) // 2]
        cover = [100 * outlines[track, frame].intersection(box(w, s, e, n)).area / box(w, s, e, n).area for s, n, w, e in AOIS.values()]
        print(name(track, frame), len(dates), dates[0], dates[-1], f"pairs {len(pairs)}", "North %.0f%% South %.0f%%" % tuple(cover),
              "slides:", ", ".join(k for k, (la, lo) in SLIDES.items() if outlines[track, frame].contains(Point(lo, la))))
        print("   linked", *[f"{g[0]}-{g[-1]} ({len(g)})" for g in periods(dates, pairs)])
        for first, second in pairs:
            ax.plot([day(first), day(second)], [-row, -row], color="#2a78b5", lw=7, solid_capstyle="butt", zorder=1)
        ax.scatter([day(d) for d in dates], [-row] * len(dates), s=16, color="black", zorder=2)
    ax.set_yticks([-k for k in range(len(FRAMES))], [name(t, f) for t, f, _ in FRAMES])
    ax.plot([], [], color="#2a78b5", lw=7, label="linked by a GUNW")
    ax.scatter([], [], s=16, color="black", label="GSLC image")
    ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(.5, -.15), frameon=False, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(x=.01)
    fig.savefig(IMAGES / "mendocino_availability.png", dpi=110, bbox_inches="tight")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), subplot_kw=dict(projection=ccrs.PlateCarree()))
    for ax, extent in zip(axes, [(-126.3, -119.8, 36.9, 42.2), (-123.45, -122.3, 39.0, 40.05)]):
        ax.set_extent(extent, ccrs.PlateCarree())
        ax.add_feature(cfeature.STATES.with_scale("50m"), edgecolor="gray", linewidth=.6)
        ax.add_feature(cfeature.COASTLINE.with_scale("50m"), edgecolor="gray", linewidth=.6)
        for track, frame, color in FRAMES:
            ax.plot(*outlines[track, frame].exterior.xy, color=color, lw=1.8, ls="-" if track == 135 else "--")
        for label, (s, n, w, e) in AOIS.items():
            ax.plot([w, e, e, w, w], [s, s, n, n, s], "k", lw=2)
            if ax is axes[1]:
                ax.text(w + .02, n - .035, label, weight="bold")
        grid = ax.gridlines(draw_labels=True, linewidth=.2, color="gray")
        grid.top_labels = grid.right_labels = False
    for label, (lat, lon) in SLIDES.items():
        axes[1].plot(lon, lat, "k^", ms=6)
        axes[1].text(lon + .015, lat - .035 if label == "Plaskett" else lat + .012, label, fontsize=9)
    handles = [Line2D([], [], color=c, ls="-" if t == 135 else "--", label=name(t, f)) for t, f, c in FRAMES] + [Line2D([], [], color="k", lw=2, label="Mendocino NF North, South")]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, .02), ncol=6, frameon=False)
    fig.savefig(IMAGES / "mendocino_frames.png", dpi=100, bbox_inches="tight")


if __name__ == "__main__":
    main()
