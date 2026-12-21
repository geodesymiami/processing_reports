#!/usr/bin/env python3
"""LOS velocity of every dataset of the report relative to the area's common reference point (scripts/common_reference.py),
over the whole dataset and in the regions the report discusses. cm/yr; 2nd percentile, median, 98th percentile.

usage: velocity_common_reference.py

Examples:
  velocity_common_reference.py
"""
import datetime as dt

import h5py
import numpy as np
from scipy.spatial import cKDTree

from common_reference import AREAS, S

REFERENCE = {"colima": (19.56713, -103.60903), "hawaiipuna": (19.50942, -154.85089),
             "popo": (19.04527, -98.62784), "hawaiikilauea": (19.39904, -155.34711)}
# name: south, north, west, east
REGIONS = {
    "colima": {"Volcan de Colima summit": (19.500, 19.525, -103.630, -103.600), "southern flanks": (19.456, 19.485, -103.666, -103.573),
               "Nevado de Colima": (19.545, 19.600, -103.640, -103.580)},
    "hawaiipuna": {"fissure zone": (19.455, 19.495, -154.915, -154.870)},
    "popo": {"west of crater": (19.010, 19.035, -98.670, -98.640), "south-west of crater": (18.990, 19.010, -98.660, -98.630)},
    "hawaiikilauea": {"uplift north-west of caldera": (19.360, 19.400, -155.340, -155.300), "south-east far field": (19.280, 19.320, -155.250, -155.200)},
}


def velocity(path, ref):
    """Velocity (cm/yr), latitude and longitude of the valid pixels, minus the median velocity of the 9 pixels nearest ref."""
    with h5py.File(f"{S}/{path}") as h:
        g = h["HDFEOS/GRIDS/timeseries"]
        d = g["observation/displacement"][:]
        dates = [dt.datetime.strptime(x.decode(), "%Y%m%d") for x in g["observation/date"][:]]
        lat, lon = g["geometry/latitude"][:].ravel(), g["geometry/longitude"][:].ravel()
    t = np.array([(x - dates[0]).days / 365.25 for x in dates])
    d = d.reshape(len(t), -1)
    ok = np.isfinite(d).all(0) & np.isfinite(lat) & np.isfinite(lon)
    v = np.polyfit(t, d[:, ok], 1)[0] * 100
    lat, lon = lat[ok], lon[ok]
    scale = np.cos(np.radians(ref[0]))
    _, idx = cKDTree(np.c_[lat, lon * scale]).query([ref[0], ref[1] * scale], k=9)
    return v - np.median(v[idx]), lat, lon


def stats(v):
    return "n/a" if v.size < 20 else "%6.1f %6.1f %6.1f" % tuple(np.percentile(v, [2, 50, 98]))


def main():
    for area, paths in AREAS.items():
        print(f"== {area} (p2 median p98)")
        for path in paths:
            v, lat, lon = velocity(path, REFERENCE[area])
            parts = [f"all {stats(v)}"]
            for name, (s, n, w, e) in REGIONS[area].items():
                parts.append(f"{name}: {stats(v[(lat >= s) & (lat <= n) & (lon >= w) & (lon <= e)])}")
            print(f"  {path.split('/')[0]:40s} " + " | ".join(parts))


if __name__ == "__main__":
    main()
