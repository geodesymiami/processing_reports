#!/usr/bin/env python3
"""Timeline of the GSLC dates and GUNW pairs of the 8 Appalachia frames at the ASF (availability.png)."""
import argparse, re
from datetime import datetime as T
import asf_search as asf
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BAD = {(47,20):["20251101_20251125","20251125_20251207","20251207_20251219"], (127,70):["20260424_20260518","20260518_20260530"]}
OCT = {47:"20261015_20261027",119:"20261020_20261101",127:"20261021_20261102",26:"20261014_20261026"}
FR = [(47,20),(47,19),(119,20),(119,19),(127,70),(127,71),(26,70),(26,71)]
if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  availability.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    fig, ax = plt.subplots(figsize=(12,4.6)); day = lambda s: T.strptime(s,"%Y%m%d")
    for k,(t,f) in enumerate(FR):
        dates = lambda level: [re.findall(r"_(\d{8})T", x.properties["sceneName"]) for x in asf.search(platform="NISAR",processingLevel=level,relativeOrbit=t,frame=f,start="2025-09-01")]
        g = sorted({d[0] for d in dates("GSLC")}); p = sorted({(d[0],d[2]) for d in dates("GUNW")})
        for a,b in p:
            n=f"{a}_{b}"; c="#c0392b" if n in BAD.get((t,f),[]) else "#e69f00" if n==OCT[t] else "#2a78b5"
            ax.plot([day(a),day(b)],[-k,-k],color=c,lw=7,solid_capstyle="butt",zorder=1)
        ax.scatter([day(d) for d in g],[-k]*len(g),s=16,color="black",zorder=2)
        print(f"{'AD'[t in (127,26)]}{t} F{f}", len(g), g[0], g[-1], len(p))
    ax.set_yticks([-k for k in range(8)], [f"{'AD'[t in (127,26)]}{t} F{f}" for t,f in FR]); ax.axhline(-3.5,color="gray",lw=.6)
    for c,l in (("#2a78b5","GUNW, good screen"),("#e69f00","GUNW, screen repaired or left out"),("#c0392b","GUNW, incoherent")): ax.plot([],[],color=c,lw=7,label=l)
    ax.scatter([],[],s=16,color="black",label="GSLC image"); ax.legend(ncol=4,loc="upper center",bbox_to_anchor=(.5,-.1),frameon=False,fontsize=9)
    ax.spines[["top","right"]].set_visible(False); ax.margins(x=.01); fig.savefig("availability.png",dpi=110,bbox_inches="tight")
