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
for name, f in runs.items():
    with h5py.File(f) as h:
        g = h["HDFEOS/GRIDS/timeseries/observation"]
        d = g["displacement"][:]; dates = [dt.datetime.strptime(x.decode(), "%Y%m%d") for x in g["date"][:]]
        t = np.array([(x - dates[0]).days/365.25 for x in dates])
        ok = np.isfinite(d).all(0)
        if ok.sum() == 0: print(name, "no valid pixels", d.shape); continue
        dd = d[:, ok]
        v = np.polyfit(t, dd, 1)[0] * 100
        print(f"{name}: shape={d.shape[1:]} ndates={len(t)} span={t[-1]:.2f}yr valid={ok.mean():.0%} vel cm/yr p2={np.percentile(v,2):.1f} p50={np.percentile(v,50):.1f} p98={np.percentile(v,98):.1f}")
