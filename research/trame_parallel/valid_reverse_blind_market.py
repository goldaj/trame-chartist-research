"""Diagnose blind-slot mirror closures on frozen H1/D1 minute contexts."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
KEYS={'H1':('revmirror_h1_1041_v2','1d886fdd3fd8e799d3f357173c7117285c805cbe0373a648b82054a617e1954c',43800,3*tr.H1),
      'D1':('revmirror_d1_941','7b8b7266752260a24714886648d15ef10ff19dcce1208c1b255dfaa2189a3690',1826,2*tr.DAY)}
def go(w):
    f=np.zeros(len(w),int);b=f.copy();new=f.copy()
    for j in range(3,19):
        u=w[:,:j];m=u-u[:,::-1];non=(m!=0).any(1)
        p=np.array([pow(3,k,35) for k in range(j)])
        untouched=(p!=p[::-1])
        blind=~(m[:,untouched]!=0).any(1)
        ok=non&((m@p)%35==0)&(f==0)
        f[ok]=j;b[ok&blind]=j
        a=np.array([pow(3,k,77) for k in range(j)])
        ne=non&((m@a)%77==0)&(new==0);new[ne]=j
    return f,b,new

def run():
    f=Path('input');tr.validate_minute_sources(f,Path('input-manifest.json'))
    mt,mx=read('M1',f,60);assert mt.max()<=tr.END
    out={}
    for hz,(d,pin,n,lag) in KEYS.items():
        path=Path('experiments-local',d,'a','private_predictions.npz')
        assert sha256(path.read_bytes()).hexdigest()==pin
        with np.load(path,allow_pickle=False) as z:t=z['t']
        assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<tr.END
        g=(t-lag)[:,None]-60*np.arange(17,-1,-1)
        j=np.minimum(np.searchsorted(mt,g),len(mt)-1)
        o,c,v=[mx[j,k] for k in (0,3,4)]
        exact=(mt[j]==g).all(1)&np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)&(o>0).all(1)&(c>0).all(1)
        ok=exact&(v>0).all(1)
        a,b,r=go((np.sign(c[ok]-o[ok])+1).astype(int))
        assert np.all((b==0)|(b==a))
        out[hz]=dict(n=n,source_complete=int(exact.sum()),all_volume=int(ok.sum()),
                     block_35=int((a>0).sum()),block_77=int((r>0).sum()),pure_blind_35=int((b>0).sum()),
                     arrivals_changed=int((a!=r).sum()),both=int(((a>0)&(r>0)).sum()),
                     same_closure=int(((a>0)&(a==r)).sum()),by_blind_len=np.bincount(b[b>0]).tolist())
    return out
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
