"""Compressed hour and high-volume event response."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read, check as wkcheck
PROTOCOL="28a19b2cd93d31bfa857ceb9623931bca396e3a1"

def windows(t,x,o):
    h=tr.H1
    want=o[:,None]-np.arange(23,-1,-1)*h
    ix=np.clip(np.searchsorted(t,want),0,len(t)-1)
    return x[ix],(t[ix]==want).all(1)

def encode(x):
    o,h,l,c,v=np.moveaxis(x,-1,0)
    d=h-l
    body=np.divide(c-o,d,out=np.zeros_like(d),where=d>0)
    low=(np.abs(body)<np.median(np.abs(body),axis=1)[:,None])
    high=(v>np.median(v,axis=1)[:,None]).reshape(-1,2,12)
    low=low.reshape(-1,2,12)
    sign=np.sign(body.reshape(-1,2,12)[:,:,1:])
    def four(mask):
        m=mask[:,:,:-1]
        return np.stack((m.mean(2),(m*sign).mean(2)),axis=2).reshape(-1,4)
    return dict(body=four(low),cross=four(low & high),shift=four(low & np.roll(high,3,axis=2)))

def check():
    wkcheck()
    t=np.arange(1,26)*tr.H1
    o=np.array([24*tr.H1])
    x=np.tile([8.,10.,6.,10.,1.],(25,1))
    x[::2,3]=8.
    x[::2,4]=2.
    a,ok=windows(t,x,o)
    assert a.shape==(1,24,5) and ok.all()
    assert not windows(t[1:],x[1:],o)[1].any()
    x[-1]*=17
    b,_=windows(t,x,o)
    np.testing.assert_array_equal(a,b)
    for k,v in encode(a).items():
        np.testing.assert_array_equal(v,encode(a*10)[k])
    g=encode(a)
    w=a.copy();w[:,:,4]=np.roll(w[:,:,4],1,axis=1)
    f=encode(w)
    np.testing.assert_array_equal(g["body"],f["body"])
    assert (g["cross"]>f["cross"]).all()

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
