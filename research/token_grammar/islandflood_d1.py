"""Contiguous islands of large signed intraday movement."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.tropical_d1 import PERM
DAY=tr.DAY
PROTOCOL="95457dce422c1ff73e77d9329e986ed9cae51edf"

def encode(x, runs):
    v=np.abs(x)
    columns=[]
    for threshold in (.5,.75):
        hi=v>np.quantile(v,threshold,axis=1)[:,None]
        for direction in (1,-1):
            mask=hi&(direction*x>0)
            if runs:
                streak=np.zeros(len(x),dtype=int)
                best=streak.copy()
                for active in mask.T:
                    streak=np.where(active,streak+1,0)
                    best=np.maximum(best,streak)
                columns.append(best/24)
            else:
                columns.append(mask.mean(1))
    return np.column_stack(columns)

def check():
    tr.check()
    u=np.r_[np.ones(8)*3,-np.ones(8)*2,np.ones(8)][None,:]
    v=u[:,np.ravel(np.column_stack((np.arange(8),np.arange(8,16),np.arange(16,24))))]
    np.testing.assert_array_equal(encode(u,False),encode(v,False))
    np.testing.assert_array_equal(encode(u,False),encode(u[:,PERM],False))
    assert encode(u,True)[0,0]>encode(v,True)[0,0]
    np.testing.assert_array_equal(encode(u,True),encode(u*7,True))
    np.testing.assert_array_equal(encode(np.zeros((1,24)),True),np.zeros((1,4)))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    obs=dict(margins=encode(a,False),cross=encode(a,True),shift=encode(a[:,PERM],True))
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*DAY)
        ev=ok&(m==k)
        if trn.sum()<90 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adjust],y[adjust],p[adjust],{k:z[adjust] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjust,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    a=p.parse_args()
    run(a.data,a.out)
