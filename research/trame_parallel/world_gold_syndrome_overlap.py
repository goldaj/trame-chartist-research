"""Audit gold-path alteration of BTC/PAXG position signatures at fixed endpoints."""
import json
from pathlib import Path
import numpy as np
from research.trame_parallel.world_gold_age import gold,H,tape
from research.trame_parallel.world_gold_path import decompose

def signature(x):
    return np.bitwise_xor.reduce((np.diff(x,axis=1)>0)*np.arange(1,8),axis=1)

def run():
    assert signature(np.array([[0,1,2,1,0,-1,-2,-3]]))[0]==3
    root=Path(".");bm,bp,rej=tape(root,"BTCUSDT")
    gm,gp,ng,z,_=gold.load(root/"gold803/source")
    ids=np.array(sorted(bm));v=np.exp(np.array([bm[t] for t in ids]))
    i=np.array(sorted(gm));u=np.array([gm[t] for t in i])
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=np.arange(stamp("2020-09-01"),stamp("2022-01-01"),H)
    grid=ts[:,None]-3*H-H*np.arange(7,-1,-1)
    x,good,_=gold.on_grid(grid,ids,v,0)
    a,valid,lag=gold.on_grid(grid,i,u,0)
    assert not lag[valid].any()
    ok=good.all(1)&valid.all(1)
    for lag in (1,6):
        _,vv,_=gold.on_grid(grid-lag*H,i,u,0)
        ok&=vv.all(1)
    x=x[ok];a=a[ok];line,rev,phase=decompose(a)
    k=signature(x)
    native=signature(x-a); anchor=signature(a)
    b=(native==anchor)&(native!=0)
    out={}
    for name,p in (("linear_paxg",x-line),("reversed_paxg",x-rev),("usdt",x)):
        z=signature(p)
        e=(z==anchor)&(z!=0)
        overlap=int((b&e).sum());union=int((b|e).sum())
        assert union==int(b.sum())+int(e.sum())-overlap
        monthly={}
        key=ts[ok].astype("datetime64[s]").astype("datetime64[M]")
        for m in np.unique(key):
            row=key==m
            monthly[str(m)]=dict(n=int(row.sum()),native=int((b&row).sum()),other=int((e&row).sum()),
                both=int((b&e&row).sum()))
        out[name]=dict(both=overlap,union=union,jaccard=overlap/union,
            native_only=int((b&~e).sum()),other_only=int((~b&e).sum()),monthly=monthly)
    assert 10000<len(x)<12000
    print(json.dumps(dict(gold_pins=gp,btc_pins=bp,coverage=len(x),results=out),sort_keys=True,indent=2))
if __name__=="__main__":run()
