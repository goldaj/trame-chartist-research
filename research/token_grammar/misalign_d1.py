"""Conflict among trailing candle positions at three fixed scales."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read, check as wkcheck
PROTOCOL="ca5378fbbee6fa2c1929e42bf5bc7439b95eb943"

def windows(t,x,o):
    h=tr.H1
    want=o[:,None]-np.arange(335,-1,-1)*h
    ix=np.clip(np.searchsorted(t,want),0,len(t)-1)
    return x[ix],(t[ix]==want).all(1)

from research.token_grammar.misalign_h1 import position, disagree, check as hcheck

def encode(x):
    a,b,c=(position(x[:,-n:]) for n in (6,24,168))
    bt=position(x[:,144:168])
    ct=position(x[:,:168])
    plain=np.c_[a,b,c]
    return dict(native=b[:,None],medium=a[:,None],coarse=c[:,None],plain=plain,
                cross=np.c_[plain,disagree(a,b),disagree(b,c)],
                shift=np.c_[plain,disagree(a,bt),disagree(b,ct)])

def check():
    hcheck()
    t=np.arange(1,338)*tr.H1
    x=np.tile([7.,9.,6.,8.,1.],(337,1))
    o=np.array([336*tr.H1])
    a,ok=windows(t,x,o)
    assert a.shape==(1,336,5) and ok.all()
    assert not windows(t[1:],x[1:],o)[1].any()
    x[-1]*=17
    b,_=windows(t,x,o)
    np.testing.assert_array_equal(a,b)
    for k,v in encode(a).items():
        np.testing.assert_array_equal(v,encode(a*10)[k])

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=windows(ht,hx,t-tr.DAY)
    obs=encode(a)
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*tr.DAY)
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
