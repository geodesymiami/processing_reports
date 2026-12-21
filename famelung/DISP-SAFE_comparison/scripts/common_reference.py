#!/usr/bin/env python3
"""One reference point per area, valid in every dataset of the area and coherent in all of them.

Candidates are pixels of the SAFE run; each is looked up in the other datasets by nearest latitude/longitude.
A candidate is kept when the nearest pixel of every dataset lies within 60 m, has all dates finite and a temporal
coherence of at least --min-coherence, or of the dataset's 90th percentile where that is lower (MintPy coherence is
lower overall). Of the 50 kept closest to the SAFE run's own reference point, the one with the highest lowest coherence is printed.

usage: common_reference.py [--min-coherence C]

Examples:
  common_reference.py
  common_reference.py --min-coherence 0.9
"""
import argparse

import h5py
import numpy as np
from scipy.spatial import cKDTree

S = "/scratch/05861/tg851601"
AREAS = {
    "colima": [
        "ColimaSAFESenA49/dolphin/timeseries/S1_asc_049_dolphin_13-25_3-6_20220112-20260328_N1946W10367_N1962W10367_N1962W10357_N1946W10357.he5",
        "ColimaDISPS1SenA49/S1_asc_049_dispS1_20220112-20260328_N1946W10367_N1961W10367_N1961W10357_N1946W10357.he5",
        "ColimaRerun1SAFESenA49/dolphin_s3-6_hw8-16_ms100/timeseries/S1_asc_049_dolphin_100-17-33-3-6_20220112-20260328_N1946W10367_N1962W10367_N1962W10357_N1946W10357.he5",
    ],
    "hawaiipuna": [
        "HawaiiPunaSAFESenA124/dolphin/timeseries/S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1945W15492_N1951W15492_N1951W15483_N1945W15483.he5",
        "HawaiiPunaDISPS1SenA124/S1_asc_124_dispS1_20220105-20260327_N1945W15491_N1951W15491_N1951W15483_N1945W15483.he5",
        "HawaiiPunaRerun1SAFESenA124/dolphin_standard_ms100/timeseries/S1_asc_124_dolphin_100-13-25-3-6_20220105-20260327_N1945W15492_N1951W15492_N1951W15483_N1945W15483.he5",
        "HawaiiPunaSenA124/miaplpy_7-24_202201-202603/network_delaunay_4/S1_asc_124_miaplpy_7-24_20220105-20260327_N1944W15491_N1945W15482_N1952W15484_N1951W15493_Del4DS.he5",
        "HawaiiPunaSenA124/mintpy_4-16_202201-202603/S1_asc_124_mintpy_4-16_20220105-20260327_N1965W15517_N1965W15439_N1933W15439_N1933W15517.he5",
    ],
    "popo": [
        "PopoSAFESenD143/dolphin/timeseries/S1_desc_143_dolphin_13-25_3-6_20220106-20260328_N1898W09869_N1905W09869_N1905W09858_N1898W09858.he5",
        "PopoDISPS1SenD143/S1_desc_143_dispS1_20220106-20260328_N1899W09869_N1905W09869_N1905W09858_N1899W09858.he5",
        "PopoRerun1SAFEDispS1DownloadedSenD143/dolphin_standard_ms100/timeseries/S1_desc_143_dolphinDispS1Downloaded_100-13-25-3-6_20220106-20260328_N1898W09869_N1905W09869_N1905W09858_N1898W09858.he5",
        "PopoSenD143/miaplpy_7-24_202201-202603/network_delaunay_4/S1_desc_143_miaplpy_7-24_20220106-20260328_N1905W09857_N1907W09868_N1899W09870_N1897W09858_Del4DS.he5",
        "PopoSenD143/mintpy_4-16_202201-202603/S1_desc_143_mintpy_4-16_20220106-20260328_N1930W09947_N1930W09783_N1872W09783_N1872W09947.he5",
    ],
    "hawaiikilauea": [
        "HawaiiKilaueaSAFESenA124/dolphin/timeseries/S1_asc_124_dolphin_13-25_1-4_20220105-20260327_N1928W15536_N1940W15536_N1940W15520_N1928W15520.he5",
        "HawaiiKilaueaDISPS1SenA124/S1_asc_124_dispS1_20220105-20260327_N1928W15535_N1940W15535_N1940W15520_N1928W15520.he5",
        "HawaiiKilaueaRerun1SAFESenA124/dolphin_standard_ms100/timeseries/S1_asc_124_dolphin_100-13-25-3-6_20220105-20260327_N1928W15536_N1940W15536_N1940W15520_N1928W15520.he5",
        "HawaiiKilaueaSenA124/miaplpy_7-24_202201-202603/network_delaunay_4/S1_asc_124_miaplpy_7-24_20220105-20260327_N1925W15535_N1928W15519_N1943W15521_N1940W15537_Del4DS.he5",
        "HawaiiKilaueaSenA124/mintpy_4-16_202201-202603/S1_asc_124_mintpy_4-16_20220105-20260327_N1946W15599_N1946W15507_N1896W15507_N1896W15599.he5",
    ],
}
MAX_DIST_M = 60.0
NEAREST = 50


def load(path):
    """Latitude, longitude, valid (all dates finite) and temporal coherence, flattened; and the file's reference point."""
    with h5py.File(f"{S}/{path}") as h:
        g = h["HDFEOS/GRIDS/timeseries"]
        lat = g["geometry/latitude"][:].ravel()
        lon = g["geometry/longitude"][:].ravel()
        valid = np.isfinite(g["observation/displacement"][:]).all(0).ravel()
        coh = np.nan_to_num(g["quality/temporalCoherence"][:].ravel())
        ref = (float(h.attrs["REF_LAT"]), float(h.attrs["REF_LON"]))
    ok = np.isfinite(lat) & np.isfinite(lon)
    return lat[ok], lon[ok], valid[ok], coh[ok], ref


def threshold(coh, valid, min_coherence):
    """--min-coherence, or the dataset's 90th percentile of temporal coherence where that is lower."""
    return min(min_coherence, float(np.percentile(coh[valid], 90)))


def metres(lat, lon, lat0):
    return np.c_[lat * 111320.0, lon * 111320.0 * np.cos(np.radians(lat0))]


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--min-coherence", type=float, default=0.95, help="temporal coherence every dataset needs at the point, capped at its 90th percentile (default: 0.95)")
    args = parser.parse_args()
    for area, paths in AREAS.items():
        lat, lon, valid, coh, ref = load(paths[0])
        lat0 = float(np.mean(lat))
        keep = valid & (coh >= threshold(coh, valid, args.min_coherence))
        cand = metres(lat[keep], lon[keep], lat0)
        min_coh = coh[keep].copy()
        for path in paths[1:]:
            olat, olon, ovalid, ocoh, _ = load(path)
            dist, idx = cKDTree(metres(olat, olon, lat0)).query(cand)
            good = (dist <= MAX_DIST_M) & ovalid[idx] & (ocoh[idx] >= threshold(ocoh, ovalid, args.min_coherence))
            min_coh = np.where(good, np.minimum(min_coh, ocoh[idx]), -1)
        good = min_coh >= 0
        if not good.any():
            print(f"{area}: no pixel valid with coherence >= {args.min_coherence} in all {len(paths)} datasets")
            continue
        target = metres(np.array([ref[0]]), np.array([ref[1]]), lat0)[0]
        dist = np.where(good, np.hypot(*(cand - target).T), np.inf)
        nearest = np.argsort(dist)[:min(NEAREST, int(good.sum()))]
        best = nearest[np.argmax(min_coh[nearest])]
        print(f"{area}: refPointLat={lat[keep][best]:.5f} refPointLon={lon[keep][best]:.5f}  min coherence {min_coh[best]:.2f}, "
              f"{np.hypot(*(cand[best] - target)):.0f} m from the SAFE reference, {good.sum()} candidates")


if __name__ == "__main__":
    main()
