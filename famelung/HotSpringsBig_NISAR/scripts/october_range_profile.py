#!/usr/bin/env python3
import argparse,h5py,numpy as np,glob,os,re
from multiprocessing import Pool
from scipy.interpolate import RegularGridInterpolator as RGI
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from gunw_iono_check import FR,B,S,rob
T=[(f,'20261015' if 'A47' in f else '20261020' if 'A119' in f else '20261021' if 'D127' in f else '20261014') for f in FR]
def one(a):
    fr,d=a; p=[x for x in glob.glob(f'{S}/Appalachia{fr}/interferograms/*GUNW*.h5') if d in re.findall(r'_(\d{8})T',x)[0]][0]
    with h5py.File(p) as f:
        r=lambda k:f[B+k][::8,::8]
        u,i,c=r('unwrappedPhase'),r('ionospherePhaseScreen'),r('connectedComponents')
        x,y=f[B+'xCoordinates'][::8],f[B+'yCoordinates'][::8]
        G=f['science/LSAR/GUNW/metadata/radarGrid']; h=G['heightAboveEllipsoid'][:]; k=int(np.abs(h-300).argmin())
        sr=G[[q for q in G if 'slantrange' in q.lower() and G[q].ndim==3][0]][k]; gx,gy=G['xCoordinates'][:],G['yCoordinates'][:]
        w=1239e6
    rg=RGI((gy[::-1],gx),sr[::-1],bounds_error=False)(np.stack(np.meshgrid(y,x,indexing='ij'),-1))
    m=np.isfinite(u)&np.isfinite(i)&(c>0)&(c<65535)&np.isfinite(rg); l=np.bincount(c[m]).argmax(); m&=c==l
    yy,xx=np.nonzero(m); return fr,u[m]-i[m],u[m],rg[m]/1e3,xx/1e2,yy/1e2

def parse_args():
    p = argparse.ArgumentParser(description="Leave-one-out test of a common slant-range profile in the October 2026 ionosphere screens (profile.png, profile.npz).", epilog="Examples:\n  october_range_profile.py", formatter_class=argparse.RawDescriptionHelpFormatter)
    return p.parse_args()

if __name__=='__main__':
    parse_args()
    with Pool(8) as P: Z=P.map(one,T)
    lo=min(z[3].min() for z in Z); hi=max(z[3].max() for z in Z); e=np.arange(lo,hi+2,2); print('range km',lo,hi)
    def fit(Zs):  # shared range profile + one plane per frame, alternating
        pr=np.zeros(len(e)); 
        for _ in range(30):
            acc=[]
            for z in Zs:
                b=np.digitize(z[3],e)-1; A=np.c_[np.ones(z[1].size),z[4],z[5]]; rr=z[1]-pr[b]; q=np.linalg.lstsq(A[::7],rr[::7],rcond=None)[0]; s=z[1]-A@q
                acc.append([np.median(s[b==j]) if (b==j).sum()>30 else np.nan for j in range(len(e))])
            pr=np.nan_to_num(np.nanmedian(acc,0))
        return pr,np.array(acc)
    pr,acc=fit(Z); np.savez('profile.npz',e=e,pr=pr,acc=acc)
    def dr(v,z):
        A=np.c_[np.ones(v.size),z[4],z[5]]; return rob(v-A@np.linalg.lstsq(A,v,rcond=None)[0])
    print('frame: no iono | screen | screen+profile from other 7 frames | ... from other tracks only  (deramped rad)')
    for z in Z:
        o=[q for q in Z if q[0]!=z[0]]; t=[q for q in Z if q[0][3:]!=z[0][3:]]; b=np.digitize(z[3],e)-1
        print(z[0],*[round(x,2) for x in (dr(z[2],z),dr(z[1],z),dr(z[1]-fit(o)[0][b],z),dr(z[1]-fit(t)[0][b],z))])
    plt.figure(figsize=(8,4))
    for z,a in zip(Z,acc): plt.plot(e+1,a,lw=1,label=z[0].replace('Nisar',' '))
    plt.plot(e+1,pr,'k',lw=2.5,label='common'); plt.xlabel('slant range (km)'); plt.ylabel('unwrapped - screen, plane removed (rad)'); plt.legend(fontsize=7,ncol=3); plt.savefig('profile.png',dpi=80,bbox_inches='tight')
