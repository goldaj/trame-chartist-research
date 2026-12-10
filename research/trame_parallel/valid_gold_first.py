"""Audit hypothetical first-touch signs in exact-hour BTC/PAXG bar pairs."""
from collections import Counter
import json
from pathlib import Path
import numpy as np
from research.trame_parallel.world_gold_barrier_bounds import load,btc_tape,tr

def marks(b,g,anchor,band):
    signs=set();fixed=None
    for i,bi in enumerate(([0,1,2,3],[0,2,1,3])):
        for j,gi in enumerate(([0,1,2,3],[0,2,1,3])):
            q=0
            for u,v in zip(bi,gi):
                x=b[u]-g[v]-anchor
                if x>band:q=1;break
                if x<-band:q=-1;break
            if i==0 and j==0:fixed=q
            signs.add(q)
    return signs,fixed

def run():
    b,bp,_=btc_tape(Path("crossvenue02"));g,gp,*_=load(Path("gold803/source"))
    valid=b.keys()&g.keys();log={d:(np.log(b[d]),np.log(g[d])) for d in valid}
    out={}
    for band in (.003,.006,.012):
        y=Counter()
        for d in sorted(valid):
            window=[d-i*tr.H1 for i in range(6,-1,-1)]
            if not all(j in valid for j in window):continue
            u,v=log[window[0]];anchor=u[3]-v[3]
            prior=False;hit=False
            for j in window[1:]:
                signs,fixed=marks(*log[j],anchor,band)
                now=signs.issuperset((-1,1))
                if prior and now and not hit:
                    y["cut"]+=1;y["fixed_neutral"]+=fixed==0;hit=True
                prior=len(signs)==1 and 0 not in signs
            y["n"]+=1
        out[str(band)]=dict(y)
    return dict(paxg_pins=gp,btc_pins=bp,results=out)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
