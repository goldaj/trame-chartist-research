"""Stratify gold-numeraire aliasing by already observed BTC move size."""
import json
from pathlib import Path
import numpy as np
from research.trame_parallel.world_gold_age import gold,H,w,tape


def summarize(ref,fresh,late,hit):
    return {"n":int(hit.sum()),
            "sign_diff_fresh":int(((ref[:,0]!=fresh[:,0])&hit).sum()),
            "word_diff_fresh":int(((ref[:,1]!=fresh[:,1])&hit).sum()),
            "lagged_word_changed":int(((late[:,1]!=fresh[:,1])&hit).sum()),
            "lagged_word_changed_with_same_sign":int(((late[:,1]!=fresh[:,1])&(late[:,0]==fresh[:,0])&hit).sum())}


def main():
    x=np.array([[0,1,2,3,4,5,6.]])
    z=np.array([[0,2,4,2,3,5,6.]])
    a,b=w(x),w(z)
    assert a[0,0]==b[0,0] and a[0,1]!=b[0,1]
    np.testing.assert_array_equal(w(x+3),a)
    root=Path(".");bm,bp,rej=tape(root,"BTCUSDT")
    gm,gp,ng,z,_=gold.load(root/"gold803/source")
    ids=np.array(sorted(bm));v=np.exp(np.array([bm[t] for t in ids]))
    i=np.array(sorted(gm));u=np.array([gm[t] for t in i])
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=np.arange(stamp("2020-09-01"),stamp("2022-01-01"),H)
    grid=ts[:,None]-3*H-H*np.arange(6,-1,-1)
    x,good,_=gold.on_grid(grid,ids,v,0)
    ref=w(x); all_=good.all(1);m={}
    for lag in (0,1,6):
        a,b,k=gold.on_grid(grid-lag*H,i,u,0)
        assert not k[b].any()
        all_&=b.all(1);m[lag]=w(x-a)
    assert all_.sum()==11477
    size=abs(x[:,-1]-x[:,-2]);assert np.isfinite(size[all_]).all()
    g=np.digitize(size,[.001,.005])
    out={lag:{str(j):summarize(ref,m[0],m[lag],all_&(g==j)) for j in range(3)} for lag in (1,6)}
    print(json.dumps(dict(gold_pins=gp,btc_pins=bp,results=out),sort_keys=True,indent=2))


if __name__=="__main__":
    main()
