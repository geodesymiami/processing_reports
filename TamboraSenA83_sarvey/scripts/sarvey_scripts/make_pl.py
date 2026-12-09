"""Cut miaplpy phase_series.h5 to the inputs_small box; build a phase-linked slcStack and DS masks."""
import h5py, numpy as np, os, shutil, sys
proj, area = sys.argv[1:3]; mia = os.path.join(proj, 'miaplpy_201410_202605')
small = os.path.join(proj, 'inputs_' + area, 'slcStack.h5')
with h5py.File(small) as s, h5py.File(os.path.join(mia, 'inputs/slcStack.h5')) as f:
    x0 = int(s.attrs['SUBSET_XMIN']) - int(f.attrs.get('SUBSET_XMIN', 0)); y0 = int(s.attrs['SUBSET_YMIN']) - int(f.attrs.get('SUBSET_YMIN', 0))
    L, W = s['slc'].shape[1:]; dates = s['date'][()]
    assert np.array_equal(dates, f['date'][()])
    assert np.array_equal(s['slc'][5], f['slc'][5, y0:y0+L, x0:x0+W]), 'box mismatch'
    sattrs = dict(s.attrs)
print('box', x0, y0, W, L)
os.makedirs(os.path.join(proj, 'inverted_' + area), exist_ok=True)
out = os.path.join(proj, 'inverted_' + area, 'phase_series.h5')
with h5py.File(os.path.join(mia, 'inverted/phase_series.h5')) as p, h5py.File(out, 'w') as o:
    assert np.array_equal(p['date'][()], dates)
    for k, v in p.attrs.items(): o.attrs[k] = v
    for k in ('LENGTH', 'WIDTH', 'SUBSET_XMIN', 'SUBSET_XMAX', 'SUBSET_YMIN', 'SUBSET_YMAX'):
        if k in sattrs: o.attrs[k] = sattrs[k]
    for k in p:
        d = p[k]
        o[k] = d[..., y0:y0+L, x0:x0+W] if d.ndim >= 2 else d[()]
        for a, v in d.attrs.items(): o[k].attrs[a] = v
    amp = o['amplitude'][()]; ph = o['phase'][()]; tc = o['temporalCoherence'][()]; shp = o['shp'][()]
print('PL tcoh[0],[1] median', np.median(tc[0]), np.median(tc[1]), 'shp median', np.median(shp), 'shp<=20', int((shp <= 20).sum()))
os.makedirs(os.path.join(proj, 'inputs_' + area + '_pl'), exist_ok=True)
pl = os.path.join(proj, 'inputs_' + area + '_pl', 'slcStack.h5')
shutil.copy2(small, pl)
shutil.copy2(os.path.join(proj, 'inputs_' + area, 'geometryRadar.h5'), os.path.join(proj, 'inputs_' + area + '_pl', 'geometryRadar.h5'))
with h5py.File(pl, 'a') as o:
    o['slc'][...] = (amp * np.exp(1j * ph)).astype(np.complex64)
os.makedirs(os.path.join(proj, 'masks_' + area), exist_ok=True)
for thr in (0.6, 0.7, 0.8):
    m = (tc[1] >= thr) & (shp > 20)
    fn = os.path.join(proj, 'masks_' + area, 'mask_ds_plcoh%d_shp20.h5' % round(thr * 100))
    with h5py.File(fn, 'w') as o:
        o.create_dataset('mask', data=m)
        for k, v in sattrs.items(): o.attrs[k] = v
        o.attrs['FILE_TYPE'] = 'mask'
    print(fn, int(m.sum()))
with h5py.File(small) as s:
    raw = s['slc'][()]
d = np.angle(raw[100] * np.conj(raw[0]) * np.conj(np.exp(1j * (ph[100] - ph[0]))))
print('sign check: |mean exp(i(raw_ifg - pl_ifg))| =', abs(np.exp(1j * d).mean()), ' with conj:', abs(np.exp(1j * np.angle(raw[100] * np.conj(raw[0]) * np.exp(1j * (ph[100] - ph[0])))).mean()))
