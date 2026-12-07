"""Balanced logistic correction on the CUT decision margin."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="40926d6a2348e039afd3f1fd2a2095c4036dc638"

from research.token_grammar.fouriermap_d1 import encode, check as common_check

def logit(q):
    p=np.clip(q,1e-6,1-1e-6)
    return np.log(p/(1-p))

def sigmoid(a):
    return 1/(1+np.exp(-np.clip(a,-40,40)))

def fit(z,q,p,y,train,ev):
    x=z[train];v=y[train]
    if not v.any() or v.all(): return q[ev].copy()
    w=np.where(v,.5/v.sum(),.5/(~v).sum())
    off=logit(q[train])-logit(p[train])
    b=np.zeros(x.shape[1])
    I=.1*np.eye(len(b))
    for _ in range(8):
        h=sigmoid(off+x@b)
        g=x.T@(w*(h-v))+.1*b
        H=x.T@(x*(w*h*(1-h))[:,None])+I
        b-=.5*np.linalg.solve(H,g)
    return sigmoid(logit(q[ev])+z[ev]@b)

def check():
    common_check()
    x=np.arange(100,dtype=float)[:,None]/50-1
    y=x[:,0]>-.4
    q=np.full(100,.5); p=q.copy(); t=np.arange(100)%2==0
    v=fit(x,q,p,y,t,~t)
    assert v[-1]>.5 and v[0]<.5
    y[~t]=~y[~t]
    np.testing.assert_array_equal(v,fit(x,q,p,y,t,~t))
    y[t]=True
    np.testing.assert_array_equal(fit(x,q,p,y,t,~t),q[~t])

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    x,ok=encode(ht,hx[:,3],t-tr.H1)
    m=tr.month(t); pred={k:q.copy() for k in ("base","intercept","ridge","cross")}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        z=(x-x[train].mean(0))/np.maximum(.1,x[train].std(0))
        pred["ridge"][ev]=tr.fit(z,q,y,train,ev)
        c=np.ones((len(z),1))
        pred["intercept"][ev]=fit(c,q,p,y,train,ev)
        pred["cross"][ev]=fit(np.c_[c,z],q,p,y,train,ev)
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
