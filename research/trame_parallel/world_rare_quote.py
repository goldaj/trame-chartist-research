"""Audit whether the BTC denominator changes a closure, not whether it forecasts."""
import json
from pathlib import Path
import numpy as np
from research.token_grammar.triangleecho_h1_864 import tape
from research.token_grammar.recencyfreq_h1_1020 import cuts
H=3600

def run(root):
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=np.arange(stamp("2021-04-01"),stamp("2022-01-01"),H)
    grid=ts[:,None]-3*H-H*np.arange(10,-1,-1)
    names=("ETHBTC","ETHUSDT","BTCUSDT")
    inputs={k:tape(root,k) for k in names}
    ok=np.ones(len(ts),bool);z={}
    for n,(records,_,_) in inputs.items():
        t=np.array(sorted(records)); v=np.array([records[j] for j in t])
        j=np.minimum(np.searchsorted(t,grid),len(t)-1)
        z[n]=v[j]
        ok&=(t[j]==grid).all(1)
    assert ok.sum()>5000 and grid.max()<stamp("2022-01-01")
    let=lambda p:np.where(np.abs(d:=np.diff(p[ok],axis=1))>.001,np.sign(d),0).astype(int)
    a=let(z["ETHBTC"]);c=cuts(a)[:,0]
    out={}
    for name,p in (("relative_synthetic",z["ETHUSDT"]-z["BTCUSDT"]),("ETHUSDT",z["ETHUSDT"]),("BTCUSDT",z["BTCUSDT"])):
        b=let(p);q=cuts(b)[:,0]
        out[name]=dict(cuts=int((q>0).sum()),letters_differ=int((a!=b).sum()),
            changed=int((c!=q).sum()),moved=int(((c!=q)&(c>0)&(q>0)).sum()),
            lost=int(((c>0)&(q==0)).sum()),new=int(((c==0)&(q>0)).sum()))
    return dict(n=int(ok.sum()),n_direct=int((c>0).sum()),results=out,pins={k:inputs[k][1] for k in names})
if __name__=="__main__":print(json.dumps(run(Path(".")),sort_keys=True,indent=2))
