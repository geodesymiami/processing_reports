"""Statistics and agreement for sarvey p2 results (final second-order time series)."""
import glob, h5py, numpy as np, os, re, sys, datetime as dt
proj, area = sys.argv[1:3]
d = os.path.join(proj, 'sarvey')
with h5py.File(os.path.join(proj, 'inputs_%s/slcStack.h5' % area)) as h:
    dates = [dt.datetime.strptime(x.decode(), '%Y%m%d') for x in h['date'][()]]; wl = float(h.attrs['WAVELENGTH'])
t = np.array([(x - dates[0]).days / 365.25 for x in dates]); A = np.c_[t, np.ones_like(t)]
def load(f):
    with h5py.File(f) as h: ph = h['phase'][()]; xy = h['coord_xy'][()]
    disp = ph * wl / (4 * np.pi) * 1000; disp -= np.median(disp, axis=0)
    c = np.linalg.lstsq(A, disp.T, rcond=None)[0]
    return xy, c[0], (disp.T - A @ c).std(axis=0)
res = {}
files = sorted(glob.glob(os.path.join(d, 'outputs_%s_*p2*/p2_coh*_ts.h5' % area))) + [os.path.join(d, 'outputs_%s_ps_sb3_c80_g0_p1/p1_ts.h5' % area), os.path.join(d, 'outputs_%s_ds_sb3_c50_g0_mpl70s20_p1/p1_ts.h5' % area)]
for f in files:
    if not os.path.exists(f): continue
    tag = os.path.basename(os.path.dirname(f))[8:]
    xy, vel, noise = load(f); res[tag] = (xy, vel)
    log = ''.join(open(x).read() for x in glob.glob(os.path.join(d, 'sarvey_run_%s_*.log' % tag)))
    aps = re.findall(r'Only (\d+) points for APS', log); red = re.findall(r'Reduce the dense point set by (\d+)', log)
    p1 = h5py.File(os.path.join(os.path.dirname(f), 'p1_ts.h5'))['phase'].shape[0]
    print('%-40s p1 %6d  final %7d  vel p5/med/p95 %6.1f %5.1f %5.1f std %5.1f | ts noise med %5.1f | APS warn %s | densif. reduced by %s' % (tag, p1, len(vel), *np.percentile(vel, [5, 50, 95]), vel.std(), np.median(noise), aps or '-', red or '-'))
print('\nvelocity agreement at common pixels (median diff removed): n, std, |d|>5 mm/yr')
tags = list(res)
for i, a in enumerate(tags):
    for b in tags[i + 1:]:
        ka = {tuple(p): k for k, p in enumerate(res[a][0])}
        idx = [(ka[tuple(p)], k) for k, p in enumerate(res[b][0]) if tuple(p) in ka]
        if len(idx) < 50: continue
        ia, ib = np.array(idx).T; dv = res[a][1][ia] - res[b][1][ib]; dv -= np.median(dv)
        print('%-40s %-40s n %6d  std %5.2f  %4.1f%%' % (a, b, len(idx), dv.std(), 100 * (abs(dv) > 5).mean()))
