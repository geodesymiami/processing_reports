#!/usr/bin/env python3
"""Coherence between A135 F21 images on 48 patches in Mendocino NF South, across the January to June 2026 gap of F22."""
import argparse
import h5py,numpy as np,glob,os,re
from scipy.ndimage import uniform_filter
from pyproj import Transformer
argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  mendocino_gap_coherence.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
S=os.environ['SCRATCHDIR'];F={}
for p in glob.glob(S+'/NorthCalifF21NisarA135/data/*GSLC*.h5'): F[re.search(r'_(\d{8})T',os.path.basename(p))[1]]=p
G='science/LSAR/GSLC/grids/frequencyA/'
print(len(F),'dates');D=['20251213','20251225','20260106','20260118','20260623','20260705','20260717','20261208'];D=[d for d in D if d in F]
f0=h5py.File(F[D[0]]);x=f0[G+'xCoordinates'][:];y=f0[G+'yCoordinates'][:];e=int(f0[G+'projection'][()]);t=Transformer.from_crs(4326,e,always_xy=True)
P=[]
for la in np.linspace(39.2,39.5,6):
    for lo in np.linspace(-123.15,-122.6,8):
        X,Y=t.transform(lo,la);P.append((int(abs(y-Y).argmin()),int(abs(x-X).argmin())))
Z={}
from concurrent.futures import ProcessPoolExecutor
def load(d):
    f=h5py.File(F[d]);yy=f[G+'yCoordinates'][:];xx=f[G+'xCoordinates'][:];o=[]
    for r,c in P:
        r2=int(abs(yy-y[r]).argmin());c2=int(abs(xx-x[c]).argmin());o.append(f[G+'HH'][r2:r2+768,c2:c2+768])
    return np.nan_to_num(np.stack(o))
W=21;ml=lambda a:uniform_filter(a,W)[W//2::W,W//2::W]
def coh(a,b):
    q=a*b.conj();n=ml(q.real)+1j*ml(q.imag);return np.median(abs(n)/np.sqrt(ml(abs(a)**2)*ml(abs(b)**2)+1e-30))
with ProcessPoolExecutor(8) as ex: Z=dict(zip(D,ex.map(load,D)))
def pr(a,b,sh=0): 
    v=[coh(p,np.roll(q,(300,300),(0,1)) if sh else q) for p,q in zip(Z[a],Z[b])];print(a,b,'shifted (noise)' if sh else '','median %.2f p90 %.2f'%(np.median(v),np.percentile(v,90)))
for i,a in enumerate(D):
    for b in D[i+1:]: pr(a,b)
pr(D[2],'20260623',1)
