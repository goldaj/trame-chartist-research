"""Decompose unresolved BTC/PAXG barrier width into the narrower hourly range."""
from collections import Counter
import json
from pathlib import Path
import numpy as np
from research.trame_parallel.world_gold_barrier_bounds import load,btc_tape,tr,bounds

def run():
    b,bp,_=btc_tape(Path("crossvenue02"));g,gp,*_=load(Path("gold803/source"))
    valid=b.keys()&g.keys();z=[];stats=Counter()
    for d in sorted(valid):
        prev=d-tr.H1
        if prev not in valid:continue
        hi0,hi,lo,lo0=bounds(b[d],g[d])
        bw=np.log(b[d][1]/b[d][2]);gw=np.log(g[d][1]/g[d][2])
        w=min(bw,gw)
        assert abs(hi-hi0-w)<1e-14 and abs(lo0-lo-w)<1e-14
        anchor=np.log(b[prev][3]/g[prev][3])
        ambiguous=(hi0<anchor+.003<=hi) or (lo<=anchor-.003<lo0)
        z.append((w,ambiguous))
        stats["n"]+=1;stats["gold_narrower"]+=gw<bw
        stats["ambiguous"]+=ambiguous;stats["ambiguous_gold_narrower"]+=ambiguous and gw<bw
    t=np.array(z)
    per={k:(10000*np.quantile(w,[.1,.5,.9])).tolist() for k,w in (("all",t[:,0]),("ambiguous",t[t[:,1]==1,0]),("unambiguous",t[t[:,1]==0,0]))}
    assert stats["n"]==11646 and stats["ambiguous"]==7004
    return dict(paxg_pins=gp,btc_pins=bp,counts={k:int(v) for k,v in stats.items()},quantiles_bp=per)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
