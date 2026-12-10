"""Audit common-support sensitivity to delay of the PAXG numeraire."""
import json, numpy as np
from pathlib import Path
from research.token_grammar.hiddenmass_gold_h1_1010 import tr,load,btc_tape,letters,cut,check
LAGS=(0,1,3,6,12,24)
def run():
    check()
    b,bp,_=btc_tape(Path('crossvenue02'));g,gp,*_=load(Path('gold803/source'))
    dt,_=tr.hourly(Path('.'),54);end=dt['t'][dt['t']>=1609459200]-3*tr.H1
    assert end.max()<tr.END
    rows=[]
    for t in end:
        h=[int(t)-j*tr.H1 for j in range(6,-1,-1)]
        if all(j in b and all(j-l*tr.H1 in g for l in LAGS) for j in h):
            rows.append([[np.log(b[j][3]/b[j][0]) for j in h]]+[[np.log(g[j-l*tr.H1][3]/g[j-l*tr.H1][0]) for j in h] for l in LAGS])
    data=np.array(rows).transpose(1,0,2);a=data[0]
    def n(w):return np.array([cut(tuple(row))[0] for row in letters(w)])
    base=n(a);u=n(a-data[1]);out={}
    for l,row in zip(LAGS,data[1:],strict=True):
        p=n(a-row)
        out[l]=dict(emissions=int((p>0).sum()),vs_usdt=int((p!=base).sum()),vs_no_lag=int((p!=u).sum()),same_active_different_time=int(((p>0)&(u>0)&(p!=u)).sum()))
    assert out[0]['vs_no_lag']==0 and len(a)>8000
    return dict(n=len(a),btc_pins=bp,paxg_pins=gp,retards=out)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
