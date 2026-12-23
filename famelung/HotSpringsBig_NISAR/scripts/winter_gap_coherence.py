#!/usr/bin/env python3
import argparse,h5py,numpy as np,glob,os,re,itertools
from multiprocessing import Pool
from scipy.ndimage import uniform_filter
S=os.environ['SCRATCHDIR']; F={}
for d in('qAppalachiaF20NisarA119','AppalachiaF20NisarA119'):
    for p in glob.glob(f'{S}/{d}/data/*GSLC*.h5'): F[re.search(r'_(\d{8})T',os.path.basename(p))[1]]=p
D=sorted(F); N=1024; G='science/LSAR/GSLC/grids/frequencyA/'
P=[(r,c) for r in range(4608,64000,6144) for c in range(4608,65000,6144)]
def load(d):
    with h5py.File(F[d]) as f:
        o=(f[G+'xCoordinates'][0],f[G+'yCoordinates'][0]); return o,np.stack([f[G+'HH'][r:r+N,c:c+N] for r,c in P])
def ml(x,w): return uniform_filter(x,w)[w//2::w,w//2::w]
def coh(a,b,w):
    a=np.nan_to_num(a);b=np.nan_to_num(b)
    x=a*b.conj(); n=ml(x.real,w)+1j*ml(x.imag,w); d=ml(abs(a)**2,w)*ml(abs(b)**2,w)
    return np.where(d>0,abs(n)/np.sqrt(np.where(d>0,d,1)),np.nan)
def pair(t):
    i,j,sh=t; a=Z[i];b=Z[j]; out=[]
    for k in K: out.append(np.nanmedian(coh(a[k],np.roll(b[k],(300,300),(0,1)) if sh else b[k],W)))
    return i,j,sh,np.array(out)
if __name__=='__main__':
    argparse.ArgumentParser(description='Coherence of all pairs of A119 F20 images on sample patches, across the gap from January to June 2026.', epilog='Examples:\n  winter_gap_coherence.py', formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    with Pool(9) as p: R=p.map(load,D,chunksize=1)
    print(len(D),'dates, origins',{r[0] for r in R}); Z=np.stack([r[1] for r in R])
    v=np.isfinite(Z).all(0).reshape(len(P),-1).mean(1)*((Z!=0).all(0).reshape(len(P),-1).mean(1)); K=np.nonzero(v>.95)[0]; print('patches',len(K)); W=21
    w=[i for i,d in enumerate(D) if d<'20260201']; s=[i for i,d in enumerate(D) if d>'20260601']
    T=[(i,j,0) for i,j in itertools.combinations(range(len(D)),2)]+[(w[-1],s[0],1)]
    with Pool(24) as p: O=p.map(pair,T,chunksize=1)
    C={(i,j):o for i,j,q,o in O if not q}; print('noise floor',round(np.median(O[-1][3]),3),'p90',round(np.percentile(O[-1][3],90),3))
    q=lambda i,j:f"{np.median(C[i,j]):.2f}/{np.percentile(C[i,j],90):.2f}"
    print('consecutive (median/p90 of patches):',*[f'{D[i][2:]}_{D[i+1][2:]}:{q(i,i+1)}' for i in range(len(D)-1)])
    print('winter x later'); print('        ',*[D[j][4:].rjust(9) for j in s])
    for i in w: print(D[i],*[q(i,j).rjust(9) for j in s])
    b=max(((i,j) for i in w for j in s),key=lambda t:np.median(C[t])); print('best',D[b[0]],D[b[1]],np.round(np.sort(C[b])[::-1][:12],2))
    np.savez('gap.npz',D=D,P=np.array(P)[K],C=np.array([[C.get((i,j),np.full(len(K),np.nan)) for j in range(len(D))] for i in range(len(D))]))
    y=np.array(P)[K]; m=C[w[-1],s[0]]
    print('map 0117_0622 rows N-S'); [print(*[f"{m[(y==(r,c)).all(1)][0]:.2f}" if (y==(r,c)).all(1).any() else ' -- ' for c in sorted({c for _,c in P})]) for r in sorted({r for r,_ in P})]
