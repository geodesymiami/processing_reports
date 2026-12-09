"""Per-run statistics and pairwise velocity agreement for sarvey p1 results."""
import glob, h5py, numpy as np, os, re, sys, datetime as dt
proj, area = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'small')
with h5py.File(os.path.join(proj, 'inputs_%s/slcStack.h5' % area)) as h:
    dates = [dt.datetime.strptime(d.decode(), '%Y%m%d') for d in h['date'][()]]; wl = float(h.attrs['WAVELENGTH'])
t = np.array([(d - dates[0]).days / 365.25 for d in dates])
A = np.c_[t, np.ones_like(t)]
res = {}
d = os.path.join(proj, 'sarvey')
for o in sorted(glob.glob(os.path.join(d, 'outputs_%s_*p1' % area))):
    tag = os.path.basename(o)[8:]; f = os.path.join(o, 'p1_ts.h5')
    logs = ''.join(open(x).read() for x in sorted(glob.glob(os.path.join(d, 'sarvey_run_%s_*.log' % tag))))
    if not os.path.exists(f) or 'Finished step 2' not in logs: print(tag, 'NOT FINISHED'); continue
    with h5py.File(f) as h: ph = h['phase'][()]; xy = h['coord_xy'][()]
    disp = ph * wl / (4 * np.pi) * 1000  # mm, sarvey sign
    disp = disp - np.median(disp, axis=0)  # remove per-date spatial median (reference + common atmosphere)
    coef, *_ = np.linalg.lstsq(A, disp.T, rcond=None); vel = coef[0]
    noise = (disp.T - A @ coef).std(axis=0)
    tri = [int(x) for x in re.findall(r'Triangulating (\d+) points', logs)]
    rem = re.findall(r'removed due to low temporal coherence: (\d+)', logs)
    secs = sum(int(m) * 60 + float(s) for m, s in re.findall(r'Finished step [012] .* in (\d+) mins ([\d.]+) secs', logs))
    with h5py.File(os.path.join(d, 'outputs_' + tag, 'point_network_parameter.h5')) as h:
        gam = h['gamma'][()] if 'gamma' in h else np.array([np.nan])
    res[tag] = dict(xy=xy, vel=vel)
    print('%-34s cand %6d removed %6s final %6d | vel mm/yr p5 %6.1f med %5.1f p95 %5.1f std %5.1f | ts noise med %5.1f mm | arc gamma med %.2f | %4.0f s' % (
        tag, tri[0], rem[0] if rem else '-', len(vel), *np.percentile(vel, [5, 50, 95]), vel.std(), np.median(noise), np.nanmedian(gam), secs))
print('\npairwise velocity agreement at common pixels (after removing median difference): n, std of difference mm/yr, correlation')
tags = list(res)
for i, a in enumerate(tags):
    for b in tags[i + 1:]:
        ka = {tuple(p): k for k, p in enumerate(res[a]['xy'])}
        idx = [(ka[tuple(p)], k) for k, p in enumerate(res[b]['xy']) if tuple(p) in ka]
        if len(idx) < 20: print('%-34s %-34s n %5d' % (a, b, len(idx))); continue
        ia, ib = np.array(idx).T; dv = res[a]['vel'][ia] - res[b]['vel'][ib]; dv -= np.median(dv)
        print('%-34s %-34s n %5d  std %5.2f  r %.2f  |d|>5mm/yr %4.1f%%' % (a, b, len(idx), dv.std(), np.corrcoef(res[a]['vel'][ia], res[b]['vel'][ib])[0, 1], 100 * (abs(dv) > 5).mean()))
