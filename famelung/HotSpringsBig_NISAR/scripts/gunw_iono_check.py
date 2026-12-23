#!/usr/bin/env python3
import argparse,h5py,numpy as np,glob,os,re,csv,sys
from multiprocessing import Pool
S=os.environ['SCRATCHDIR']
FR='F20NisarA47 F19NisarA47 F20NisarA119 F19NisarA119 F70NisarD127 F71NisarD127 F70NisarD26 F71NisarD26'.split()
B='science/LSAR/GUNW/grids/frequencyA/unwrappedInterferogram/HH/'
def rob(a): return float((np.percentile(a,84)-np.percentile(a,16))/2) if a.size>50 else np.nan
def deramp(a,x,y):
    if a.size<50: return a
    G=np.c_[np.ones(a.size),x,y]; k=np.ones(a.size,bool)
    for _ in range(6):
        r=a-G@np.linalg.lstsq(G[k],a[k],rcond=None)[0]; r-=np.median(r); k=np.abs(r)<3*max(rob(r),.1)
    return r
def one(t):
    fr,p=t; n=os.path.basename(p); d=re.findall(r'_(\d{8})T',n)
    try:
        with h5py.File(p) as f:
            r=lambda k:f[B+k][::8,::8]
            u,i,c,q=r('unwrappedPhase'),r('ionospherePhaseScreen'),r('connectedComponents'),r('coherenceMagnitude')
            un=r('ionospherePhaseScreenUncertainty')
        ok=np.isfinite(u)&(u!=0)&np.isfinite(q); cc=ok&(c>0)&(c<65535)
        m=cc&np.isfinite(i); yy,xx=np.mgrid[:u.shape[0],:u.shape[1]]
        # largest component only: offsets between components are not screen errors
        if m.any():
            l=np.bincount(c[m]).argmax(); g=m&(c==l)
        else: g=m
        U,I=u[g].astype(float),i[g].astype(float); X,Y=xx[g]/1e3,yy[g]/1e3
        return dict(frame=fr,pair=f'{d[0]}_{d[2]}',version=re.search(r'_([PX]\d{5})_',n)[1],coh=round(float(np.median(q[ok])),2),cc_frac=round(cc.sum()/max(ok.sum(),1),2),iono_valid=round(m.sum()/max(cc.sum(),1),2),
          std_unw=round(rob(U),2),std_iono=round(rob(I),2),std_corr=round(rob(U-I),2),
          std_unw_dr=round(rob(deramp(U,X,Y)),2),std_corr_dr=round(rob(deramp(U-I,X,Y)),2),iono_med=round(float(np.median(I)),1) if I.size else None,
          r=round(float(np.corrcoef(U,I)[0,1]),2) if I.size>50 else None,slope=round(float(np.polyfit(I,U,1)[0]),2) if I.size>50 else None,unc=round(float(np.nanmedian(un[g])),2) if I.size else None,file=n)
    except Exception as e: return dict(frame=fr,pair='_'.join((d+['','',''])[0:3:2]),file=n,err=str(e)[:80])

def parse_args():
    p = argparse.ArgumentParser(description="Scatter of each GUNW of the 8 Appalachia frames without and with its ionosphere screen (pairs.csv in the current directory).", epilog="Examples:\n  gunw_iono_check.py", formatter_class=argparse.RawDescriptionHelpFormatter)
    return p.parse_args()

if __name__=='__main__':
    parse_args()
    T=[(f,p) for f in FR for p in sorted(glob.glob(f'{S}/Appalachia{f}/interferograms/*GUNW*.h5'))]
    with Pool(12) as P: R=P.map(one,T,chunksize=1)
    k='frame pair version coh cc_frac iono_valid std_unw std_iono std_corr std_unw_dr std_corr_dr iono_med r slope unc file err'.split()
    w=csv.DictWriter(open('pairs.csv','w'),k); w.writeheader(); w.writerows(R)
    for r in R: print(*[r.get(x,'') for x in k[:15]],r.get('err',''))
