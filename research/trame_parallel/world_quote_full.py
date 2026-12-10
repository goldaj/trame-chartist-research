"""Audit whether triangular quote aliasing persists in all three token fields."""
import json
from pathlib import Path
import numpy as np
from research.token_grammar.triangleecho_h1_864 import tape
from research.token_grammar.worldstate_h1_904 import terms

H=3600

def fields(a):
    w=terms(a)
    return np.sign(w[:,[4,5,2]]).astype(int)


def summary(a,b,mask):
    d=a[mask]!=b[mask]
    return dict(n=int(mask.sum()),field_diff=d.sum(0).tolist(),
                hamming=np.bincount(d.sum(1),minlength=4).tolist(),
                change_with_same_sign=int((~d[:,0]&d.any(1)).sum()))


def main():
    x=np.array([[0.,2.,1.,3.,5.,4.,3.]])
    np.testing.assert_array_equal(fields(x),fields(x+9))
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=np.arange(stamp("2021-04-01"),stamp("2022-01-01"),H)
    grid=ts[:,None]-3*H-H*np.arange(6,-1,-1)
    names=("ETHBTC","ETHUSDT","BTCUSDT")
    inputs={k:tape(Path("."),k) for k in names}
    ok=np.ones(len(ts),bool);z={}
    for n,(records,_,_) in inputs.items():
        t=np.array(sorted(records)); v=np.array([records[j] for j in t])
        j=np.minimum(np.searchsorted(t,grid),len(t)-1)
        z[n]=v[j]
        ok&=(t[j]==grid).all(1)
    assert ok.sum()>5000
    direct=z["ETHBTC"]
    a=fields(direct);m=np.digitize(abs(direct[:,-1]-direct[:,-2]),[.001,.005])
    s=np.sign(np.round(direct[:,-1]-direct[:,-2],12)).astype(int)
    out={}
    for name,p in (("relative_synthetic",z["ETHUSDT"]-z["BTCUSDT"]),("ETHUSDT",z["ETHUSDT"])):
        b=fields(p)
        out[name]=dict(all=summary(a,b,ok),
                       by_magnitude={i:summary(a,b,ok&(m==i)) for i in range(3)},
                       by_sign={i:summary(a,b,ok&(s==i)) for i in (-1,0,1)})
    print(json.dumps(dict(results=out,pins={k:inputs[k][1] for k in names}),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
