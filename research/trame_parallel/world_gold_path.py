"""Separate gold's end-to-end move from the shape of its path."""
import json
from pathlib import Path
import numpy as np
from research.trame_parallel.world_gold_age import gold,H,w,tape

def decompose(a):
    end=a[:,[-1]]-a[:,[0]]
    line=a[:,[0]]+end*np.linspace(0,1,a.shape[1])
    flipped=a[:,[-1]]+a[:,[0]]-a[:,::-1]
    line[:,[0,-1]]=a[:,[0,-1]]
    flipped[:,[0,-1]]=a[:,[0,-1]]
    normal=a-line
    return line,flipped,normal

def run():
    ex=np.array([[0.,2.,-1.,3.]])
    line,flip,res=decompose(ex)
    np.testing.assert_array_equal(ex[:,[0,-1]],flip[:,[0,-1]])
    np.testing.assert_array_equal(ex[:,[0,-1]],line[:,[0,-1]])
    np.testing.assert_array_equal(res[:,[0,-1]],0)
    root=Path(".");bm,bp,rej=tape(root,"BTCUSDT")
    gm,gp,ng,z,_=gold.load(root/"gold803/source")
    ids=np.array(sorted(bm));v=np.exp(np.array([bm[t] for t in ids]))
    i=np.array(sorted(gm));u=np.array([gm[t] for t in i])
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=np.arange(stamp("2020-09-01"),stamp("2022-01-01"),H)
    grid=ts[:,None]-3*H-H*np.arange(6,-1,-1)
    x,good,_=gold.on_grid(grid,ids,v,0)
    a,valid,lag=gold.on_grid(grid,i,u,0)
    assert not lag[valid].any()
    ok=good.all(1)&valid.all(1)
    for lag in (1,6):
        _,vv,_=gold.on_grid(grid-lag*H,i,u,0)
        ok&=vv.all(1)
    assert int(ok.sum())==11477
    x=x[ok];a=a[ok];line,rev,phase=decompose(a)
    for z in (line,rev):
        np.testing.assert_allclose(a[:,[0,-1]],z[:,[0,-1]],rtol=0,atol=2e-14)
    out={}
    net=lambda z:np.sign(np.round(z[:,-1]-z[:,0],12))
    base=w(x);ref=w(x-a)
    for name,y in (("linear_gold",x-line),("reversed_gold",x-rev),("gold_shape_only",x-phase)):
        v=w(y)
        if name != "gold_shape_only":np.testing.assert_array_equal(net(y),net(x-a))
        else:np.testing.assert_array_equal(net(y),net(x))
        out[name]=dict(different_words_vs_actual_gold=int((ref[:,1]!=v[:,1]).sum()),
            different_last_move_sign_vs_actual_gold=int((ref[:,0]!=v[:,0]).sum()),
            different_words_vs_usdt=int((v[:,1]!=base[:,1]).sum()),
            different_last_move_sign_vs_usdt=int((v[:,0]!=base[:,0]).sum()))
    print(json.dumps(dict(gold_pins=gp,btc_pins=bp,coverage=len(x),results=out),sort_keys=True,indent=2))
if __name__=="__main__":run()
