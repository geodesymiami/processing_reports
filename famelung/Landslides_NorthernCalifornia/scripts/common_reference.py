#!/usr/bin/env python3
"""Pick a reference point for comparing two HE5 time series: the pixel closest to the centre of the first file with a
temporal coherence of at least MIN_COH in both (files can have different strides).

usage: common_reference.py [-h] [--min-coh MIN_COH] FILE1.he5 FILE2.he5

options:
  -h, --help         show this help
  --min-coh MIN_COH  minimum temporal coherence in both files (default 0.9)

Examples:
  common_reference.py South_fine.he5 South_vvfine.he5
  common_reference.py --min-coh 0.95 a.he5 b.he5
"""
import argparse

import h5py
import numpy as np


def read(path):
    with h5py.File(path) as h:
        a = h.attrs
        coh = h["HDFEOS/GRIDS/timeseries/quality/temporalCoherence"][:]
        return coh, float(a["Y_FIRST"]), float(a["Y_STEP"]), float(a["X_FIRST"]), float(a["X_STEP"])


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Examples:\n" + __doc__.split("Examples:\n")[1],
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--min-coh", type=float, default=0.9)
    parser.add_argument("files", nargs=2)
    args = parser.parse_args()
    coh_a, ya, dya, xa, dxa = read(args.files[0])
    coh_b, yb, dyb, xb, dxb = read(args.files[1])
    rows, cols = np.nonzero(coh_a >= args.min_coh)
    lat = ya + rows * dya
    lon = xa + cols * dxa
    rb = np.round((lat - yb) / dyb).astype(int)
    cb = np.round((lon - xb) / dxb).astype(int)
    inside = (rb >= 0) & (rb < coh_b.shape[0]) & (cb >= 0) & (cb < coh_b.shape[1])
    good = np.zeros(len(rows), bool)
    good[inside] = coh_b[rb[inside], cb[inside]] >= args.min_coh
    lat, lon = lat[good], lon[good]
    centre_lat = ya + coh_a.shape[0] / 2 * dya
    centre_lon = xa + coh_a.shape[1] / 2 * dxa
    i = np.argmin((lat - centre_lat) ** 2 + ((lon - centre_lon) * np.cos(np.radians(centre_lat))) ** 2)
    print(f"{lat[i]:.5f} {lon[i]:.5f}  ({good.sum()} pixels with coherence >= {args.min_coh} in both)")


if __name__ == "__main__":
    main()
