#!/usr/bin/env python3
"""Timelines of the 8 Appalachia frames at the ASF: all GSLCs and GUNWs (images/availability.png), and the periods with effective ionospheric correction (images/availability_iono.png)."""
import argparse, re
from datetime import datetime as T
from pathlib import Path
import asf_search as asf
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path(__file__).resolve().parents[1] / "images"
BAD = {(47,20):["20251101_20251125","20251125_20251207","20251207_20251219"], (127,70):["20260424_20260518","20260518_20260530"]}
OCT = {47:"20261015_20261027",119:"20261020_20261101",127:"20261021_20261102",26:"20261014_20261026"}
FR = [(47,20),(47,19),(119,20),(119,19),(127,70),(127,71),(26,70),(26,71)]
GOOD, OCTOBER, INCOHERENT = "#2a78b5", "#e69f00", "#c0392b"
day = lambda s: T.strptime(s,"%Y%m%d")

def periods(pairs):
    """Chains of consecutive pairs: lists of dates."""
    chains = []
    for a, b in sorted(pairs):
        if chains and a <= chains[-1][-1]: chains[-1] = sorted({*chains[-1], a, b})
        else: chains.append([a, b])
    return chains

def finish(fig, ax, handles, name):
    ax.set_yticks([-k for k in range(8)], [f"{'AD'[t in (127,26)]}{t} F{f}" for t,f in FR]); ax.axhline(-3.5,color="gray",lw=.6)
    ax.set_xlim(T(2025,10,22), T(2026,12,24)); ax.set_ylim(-7.5,.6)
    for c, l in handles: ax.plot([],[],color=c,lw=7,label=l)
    ax.scatter([],[],s=16,color="black",label="GSLC image"); ax.legend(ncol=4,loc="upper center",bbox_to_anchor=(.5,-.1),frameon=False,fontsize=9)
    ax.spines[["top","right"]].set_visible(False); fig.savefig(OUT / name,dpi=110,bbox_inches="tight")

def main():
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  availability.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    (f1, a1), (f2, a2) = (plt.subplots(figsize=(12,4.6)) for _ in range(2))
    for k,(t,f) in enumerate(FR):
        dates = lambda level: [re.findall(r"_(\d{8})T", x.properties["sceneName"]) for x in asf.search(platform="NISAR",processingLevel=level,relativeOrbit=t,frame=f,start="2025-09-01")]
        g = sorted({d[0] for d in dates("GSLC")}); p = sorted({(d[0],d[2]) for d in dates("GUNW")})
        bad = BAD.get((t,f),[]); usable = [(a,b) for a,b in p if f"{a}_{b}" not in bad]
        for a,b in p:
            n=f"{a}_{b}"; a1.plot([day(a),day(b)],[-k,-k],color=INCOHERENT if n in bad else OCTOBER if n==OCT[t] else GOOD,lw=7,solid_capstyle="butt",zorder=1)
        a1.scatter([day(d) for d in g],[-k]*len(g),s=16,color="black",zorder=2)
        for a,b in usable:
            a2.plot([day(a),day(b)],[-k,-k],color="#d9d9d9" if f"{a}_{b}"==OCT[t] else GOOD,lw=7,solid_capstyle="butt",zorder=1)
        for c in periods(usable):
            a2.scatter([day(d) for d in c],[-k]*len(c),s=16,color="black",zorder=2)
            n = (day(c[-1])-day(c[0])).days
            a2.text(day(c[0])+(day(c[-1])-day(c[0]))/2, -k+.2, f"{len(c)} images, {n} days", ha="center", va="bottom", fontsize=8)
            print(f"{'AD'[t in (127,26)]}{t} F{f}", len(g), c[0], c[-1], len(c), n)
    finish(f1, a1, ((GOOD,"GUNW, good screen"),(OCTOBER,"GUNW, screen repaired or left out"),(INCOHERENT,"GUNW, incoherent")), "availability.png")
    finish(f2, a2, ((GOOD,"effective ionospheric correction"),("#d9d9d9","October 2026 step, no usable screen")), "availability_iono.png")

if __name__ == "__main__":
    main()
