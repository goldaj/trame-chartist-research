"""Quantify the contribution of the idle clock on frozen BTC contexts."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.idlegap_h1_1043 import boundaries,W
KEYS={'H1':('idlegap_h1_1043','5d5fdec6a08cc0d6febaf0be9f5253a2f6f1ec5c6193a9d8cbaa3859ffb227fd',43800,3*tr.H1),
      'D1':('idlegap_d1_943','655c589251e1c6ecfd98faa13651bc49a6a4bb100dd183971ba6a69f254c97f0',1826,2*tr.DAY)}
def run():
    f=Path('input');tr.validate_minute_sources(f,Path('input-manifest.json'))
    mt,mx=read('M1',f,60);assert mt.max()<=tr.END
    out={}
    for hz,(d,pin,n,lag) in KEYS.items():
        p=Path('experiments-local',d,'a','private_predictions.npz')
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as z:
            t=z['t']; y=z['y']; prior=z['prior']
            d1=z['cross']>prior;d2=z['trade_long']>prior
        assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<tr.END
        g=(t-lag)[:,None]-60*np.arange(W-1,-1,-1)
        j=np.minimum(np.searchsorted(mt,g),len(mt)-1)
        assert np.array_equal(mt[j],g)
        o,c,v=[mx[j,k] for k in (0,3,4)]
        assert np.all(np.isfinite(o)&np.isfinite(c)&np.isfinite(v)) and np.all(v>=0)
        x=np.where(v==0,0,np.where(c>o,1,np.where(c<o,2,3)))
        f,s,b=boundaries(x,'minute');q,u,w=boundaries(x,'trade')
        a=(v==0).any(1);m=f!=q
        assert not m[~a].any() and np.array_equal(s[~a],u[~a]) and np.array_equal(b[~a],w[~a])
        r={}
        for name,sel in (('idle',a),('no_idle',~a)):
            sc=sel&(f==q)&(f>0)
            both=sel&(f>0)&(q>0)
            r[name]=dict(n=int(sel.sum()),different_ends=int((sel&m).sum()),
                         same_arrival_different_rank=int((sc&(s!=u)).sum()),
                         same_arrival_different_spread=int((sc&(b!=w)).sum()),both=int(both.sum()),
                         direction_flips=int(((d1!=d2)&sel).sum()),
                         correct_direction_change=int(((d1==y)&sel).sum()-((d2==y)&sel).sum()))
        out[hz]=r
    return out
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
