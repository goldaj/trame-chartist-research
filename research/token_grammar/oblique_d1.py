"""One oblique stump on the same TRISCOPE inputs."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="53438fec1653a4dcfcd66c901f176d5458088990"

from research.token_grammar.fouriermap_d1 import encode, check as common_check
W=np.random.default_rng(20261207).normal(size=(12,12)).T/np.sqrt(12)

def learn(x,e):
    mid=np.median(x,axis=0)
    left=x<=mid
    n=left.sum(0); N=len(e)
    a=left.T@e; b=e.sum()-a
    ok=(n>=20)&(N-n>=20)
    gain=np.divide(a*a,n,out=np.zeros_like(a),where=n>0)+np.divide(b*b,N-n,out=np.zeros_like(b),where=n<N)
    if not ok.any():return None
    h=int(np.argmax(np.where(ok,gain,-np.inf)))
    return h,mid[h],a[h]/n[h],b[h]/(N-n[h])

def apply(z,base,yy,train,ev):
    p=learn(z[train],yy[train]-base[train])
    if p is None:return base[ev].copy()
    i,th,l,r=p
    return np.clip(base[ev]+.5*np.where(z[ev,i]<=th,l,r),0,1)

def check():
    common_check()
    x=np.arange(100,dtype=float)[:,None]
    q=np.full(100,.5); y=(x[:,0]>=40).astype(float); t=np.arange(100)<80
    v=apply(x,q,y,t,~t); assert np.all(v>.5)
    y[~t]=0
    np.testing.assert_array_equal(v,apply(x,q,y,t,~t))
    np.testing.assert_array_equal(apply(x,q,y,np.arange(100)<38,~t),q[~t])

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    x,ok=encode(ht,hx[:,3],t-tr.DAY)
    m=tr.month(t); pred={k:q.copy() for k in ("base","axis","ridge","cross")}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        z=(x-x[train].mean(0))/np.maximum(.1,x[train].std(0))
        pred["ridge"][ev]=tr.fit(z,q,y,train,ev)
        pred["axis"][ev]=apply(z,q,y,train,ev)
        pred["cross"][ev]=apply(np.c_[z,z@W],q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
