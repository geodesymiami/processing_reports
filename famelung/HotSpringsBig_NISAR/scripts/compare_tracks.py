#!/usr/bin/env python3
"""Compare the velocities of the three HotSpringsBig runs over the same dates, and of the two halves of each run."""
import argparse,h5py,glob,os,numpy as np
from datetime import datetime as T
from concurrent.futures import ProcessPoolExecutor as E
from scipy.ndimage import uniform_filter
S=os.environ['SCRATCHDIR']; st=4
def load(k,win=('20260620','20261214')):
    p=sorted(glob.glob(f'{S}/HotSpringsBigNisar{k}/dolphin_vfine_ms15/timeseries/*.he5'))[-1]
    h=h5py.File(p); a=dict(h.attrs); g=h['HDFEOS/GRIDS/timeseries']; o=g['observation']; dt=[x.decode() for x in o['date'][:]]
    i=[n for n,d in enumerate(dt) if win[0]<=d<=win[1]]; D=o['displacement'][i[0]:i[-1]+1][:,::st,::st]*100; m=g['quality/mask'][::st,::st]>0
    t=np.array([(T.strptime(dt[n],'%Y%m%d')-T(2026,6,1)).days/365.25 for n in i]); tc=t-t.mean()
    v=np.tensordot(tc,D,1)/(tc**2).sum(); v[~m|(v==0)]=np.nan
    sd=lambda s:np.tensordot(tc[s]-tc[s].mean(),D[s],1)/((tc[s]-tc[s].mean())**2).sum()
    n=len(t)//2; h1,h2=sd(slice(0,n)),sd(slice(n,None)); h1[~m]=h2[~m]=np.nan
    geo={q:a.get(q) for q in('X_FIRST','Y_FIRST','X_STEP','Y_STEP','X_UNIT','EPSG')}
    inc=g['geometry/incidenceAngle'][::st,::st]
    return k,[dt[n] for n in i],v,h1,h2,geo,np.nanmedian(np.where(m,inc,np.nan))
f=lambda x:float(x.decode() if isinstance(x,bytes) else x)
def reg(R,ref):
    g=R[5]; r=ref[5]; H,W=ref[2].shape
    y=(f(r['Y_FIRST'])+np.arange(H)*st*f(r['Y_STEP'])-f(g['Y_FIRST']))/(st*f(g['Y_STEP'])); x=(f(r['X_FIRST'])+np.arange(W)*st*f(r['X_STEP'])-f(g['X_FIRST']))/(st*f(g['X_STEP']))
    y=np.rint(y).astype(int);x=np.rint(x).astype(int); ok=np.ix_((y>=0)&(y<R[2].shape[0]),(x>=0)&(x<R[2].shape[1])); out=[]
    for A in R[2:5]:
        O=np.full((H,W),np.nan); O[ok]=A[np.ix_(y[(y>=0)&(y<A.shape[0])],x[(x>=0)&(x<A.shape[1])])]; out.append(O)
    return out
def smooth(a,n):
    w=np.isfinite(a).astype(float); s=uniform_filter(np.nan_to_num(a),n); c=uniform_filter(w,n); return np.where((c>.3)&(w>0),s/np.maximum(c,1e-6),np.nan)
if __name__=='__main__':
    argparse.ArgumentParser(description=__doc__,epilog='Examples:\n  compare_tracks.py',formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    with E(3) as p: R={r[0]:r for r in p.map(load,['A47','A119','D127'])}
    for k,r in R.items(): print(k,len(r[1]),r[1][0],r[1][-1],r[2].shape,{q:(w.decode() if isinstance(w,bytes) else w) for q,w in r[5].items()},'inc',round(float(r[6]),1))
    G={k:reg(r,R['A47']) for k,r in R.items()}; M=np.logical_and.reduce([np.isfinite(a) for g in G.values() for a in g]); print('common pixels',M.sum())
    px=st*15/1000
    for L in(0,.5,2,5,10):
        n=max(1,int(round(L/px))); s={k:[smooth(np.where(M,a,np.nan),n) for a in g] for k,g in G.items()}; q=np.logical_and.reduce([np.isfinite(a) for g in s.values() for a in g])
        c=lambda a,b:np.corrcoef(a[q],b[q])[0,1]; sd=lambda a:np.nanstd(a[q])
        print(f"smooth {L} km: std A47 {sd(s['A47'][0]):.2f} A119 {sd(s['A119'][0]):.2f} D127 {sd(s['D127'][0]):.2f} | A47-A119 std {sd(s['A47'][0]-s['A119'][0]):.2f} corr A47/A119 {c(s['A47'][0],s['A119'][0]):.2f} A47/D127 {c(s['A47'][0],s['D127'][0]):.2f} A119/D127 {c(s['A119'][0],s['D127'][0]):.2f} | halves corr A47 {c(*s['A47'][1:]):.2f} A119 {c(*s['A119'][1:]):.2f} D127 {c(*s['D127'][1:]):.2f}")
