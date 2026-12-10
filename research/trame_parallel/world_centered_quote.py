"""Centered-return grammar under alternate ETH quote representations."""
import json
from pathlib import Path
import numpy as np
from research.token_grammar.triangleecho_h1_864 import tape
H=3600

def cuts(a):
    s=a.cumsum(axis=1)
    m=(a*np.arange(1,a.shape[1]+1)).cumsum(axis=1)
    r=(a!=0)&(s==0)&((a!=0).cumsum(axis=1)>=4)
    c=r&(m==0)
    first=lambda x:(x.argmax(axis=1)+1)*x.any(axis=1)
    return first(r),first(c)

def run():
    x=np.array([[1,-1,-1,1],[1,-1,1,-1],[1,0,-1,-1]])
    np.testing.assert_equal(cuts(x),([4,4,0],[4,0,0]))
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=np.arange(stamp("2021-04-01"),stamp("2022-01-01"),H)
    grid=ts[:,None]-3*H-H*np.arange(12,-1,-1)
    assert grid.max()<stamp("2022-01-01")
    names=("ETHBTC","ETHUSDT","BTCUSDT")
    inputs={k:tape(Path("."),k) for k in names}
    ok=np.ones(len(ts),bool)
    z={}
    for name,(records,*_) in inputs.items():
        t=np.array(sorted(records)); v=np.array([records[j] for j in t])
        j=np.minimum(np.searchsorted(t,grid),len(t)-1)
        z[name]=v[j]
        ok&=(t[j]==grid).all(axis=1)
    assert ok.sum()>5000
    paths=dict(direct=z["ETHBTC"],synthetic=z["ETHUSDT"]-z["BTCUSDT"],usd=z["ETHUSDT"])
    a={k:np.where(np.abs(dr:=np.diff(p[ok],axis=1))>.001,np.sign(dr),0).astype(int) for k,p in paths.items()}
    w={k:cuts(v) for k,v in a.items()}
    v={}
    for k in ("synthetic","usd"):
        d={}
        for i,label in enumerate(("ordinary","centered")):
            p,q=w["direct"][i],w[k][i]
            d[label]=dict(direct=int((p>0).sum()),alternative=int((q>0).sum()),same_cut=int(((p>0)&(p==q)).sum()),
                changed_time=int(((p>0)&(q>0)&(p!=q)).sum()),lost=int(((p>0)&(q==0)).sum()),gained=int(((p==0)&(q>0)).sum()))
        v[k]=d
    return dict(n=int(ok.sum()),comparison=v,pins={k:inputs[k][1] for k in names})

if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
