import glob, sys, numpy as np, h5py, datetime as dt
S="/scratch/05861/tg851601"
runs = {
 "Boulder ALOS2": f"{S}/BoulderCreekSlideAlos2D169/miaplpy_77-11_201502-202505/network_delaunay_4/ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4015W12363_N4015W12338_N3997W12338_N3997W12363.he5",
 "Graham ALOS2": f"{S}/GrahamSlideAlos2D169/miaplpy_77-11_201502-202505/network_delaunay_4/ALOS2_desc_169_miaplpy_77-11_20150225-20250507_N4081W12388_N4081W12368_N4058W12368_N4058W12388.he5",
}
for p in ("BoulderCreekSlide","GrahamSlide"):
    for k in ("Early","") :
        for t in ("A135","D71"):
            f = glob.glob(f"{S}/{p}{k}Nisar{t}/dolphin/timeseries/*.he5")
            if f: runs[f"{p}{k or 'Late'} {t}"] = f[0]
for k, glob_pattern in (("Mendocino South fine", "MendocinoNFSouthNisarD143/dolphin_fine/timeseries/*.he5"),
                        ("Mendocino South vvfine", "MendocinoNFSouthNisarD143/dolphin_vvfine/timeseries/*.he5"),
                        ("Mendocino North s1_hw3", "MendocinoNFNorthNisarD143/dolphin_s1_hw3/timeseries/*.he5"),
                        ("Mendocino North vvfine", "MendocinoNFNorthNisarD143/dolphin_vvfine/timeseries/*.he5"),
                        ("Osborne Road South NISAR D143 vvfine", "OsborneRoadSlideSouthNisarD143/dolphin_vvfine/timeseries/*.he5")):
    f = glob.glob(f"{S}/{glob_pattern}")
    if f: runs[k] = f[0]
# one reference point per Mendocino site (scripts/common_reference.py); the other runs keep their own reference
REFERENCE = {"Mendocino South fine": (39.33624, -122.87685), "Mendocino South vvfine": (39.33624, -122.87685),
             "Mendocino North s1_hw3": (39.73193, -122.87657), "Mendocino North vvfine": (39.73193, -122.87657)}
only = sys.argv[1:]     # names containing one of these words
for name, f in runs.items():
    if only and not any(word in name for word in only):
        continue
    with h5py.File(f) as h:
        g = h["HDFEOS/GRIDS/timeseries/observation"]
        d = g["displacement"][:]
        if name in REFERENCE:
            a = h.attrs
            ry = int(round((REFERENCE[name][0] - float(a["Y_FIRST"])) / float(a["Y_STEP"])))
            rx = int(round((REFERENCE[name][1] - float(a["X_FIRST"])) / float(a["X_STEP"])))
            d = d - d[:, ry:ry + 1, rx:rx + 1]
        dates = [dt.datetime.strptime(x.decode(), "%Y%m%d") for x in g["date"][:]]
        t = np.array([(x - dates[0]).days/365.25 for x in dates])
        ok = np.isfinite(d).all(0)
        if ok.sum() == 0: print(name, "no valid pixels", d.shape); continue
        dd = d[:, ok]
        v = np.polyfit(t, dd, 1)[0] * 100
        print(f"{name}: shape={d.shape[1:]} ndates={len(t)} span={t[-1]:.2f}yr valid={ok.mean():.0%} vel cm/yr p2={np.percentile(v,2):.1f} p50={np.percentile(v,50):.1f} p98={np.percentile(v,98):.1f}")
