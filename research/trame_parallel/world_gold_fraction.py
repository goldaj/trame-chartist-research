"""Scale gold residual on a fixed grid, preserving net movement."""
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
    ref=w(x-line)
    observed=[]
    stability={}
    for k in range(9):
        y=x-line-(k/8.)*phase
        np.testing.assert_array_equal(y[:,[0,-1]],(x-a)[:,[0,-1]])
        s=w(y)[:,1]
        observed.append(s)
        stability[str(k)]=int((s!=ref[:,1]).sum())
    stacked=np.stack(observed)
    np.testing.assert_array_equal(stacked[-1],w(x-a)[:,1])
    moves=(stacked[1:]!=stacked[:-1]).sum(0)
    changed=stacked[-1]!=stacked[0]
    counters=dict(any_change=int((moves>0).sum()),multiple_changes=int((moves>1).sum()),
            transient=int(((moves>0)&~changed).sum()),full_change=int(changed.sum()),
            among_full_change_first_quarter=int(((stacked[2]!=stacked[0])&changed).sum()))
    print(json.dumps(dict(gold_pins=gp,btc_pins=bp,coverage=len(x),different_by_eighth=stability,
                         **counters),sort_keys=True,indent=2))
if __name__=="__main__":run()
