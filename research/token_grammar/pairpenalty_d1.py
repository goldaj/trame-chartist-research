"""Penalize training-time sensitivity to earlier window boundaries."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="d7c0adec4ecff7fa4a1e63000ac40ee57efa71ac"

def word(a):
    r=a.reshape(-1,4,6)
    vol=np.abs(r).sum(2)
    total=np.maximum(vol.sum(1,keepdims=True),1e-14)
    walk=np.concatenate((np.zeros((*r.shape[:2],1)),np.cumsum(r,axis=2)),axis=2)
    return np.concatenate((r.sum(2)/np.maximum(vol,1e-14),np.ptp(walk,axis=2)/total,
                           vol/total,(r>0).mean(2)),axis=1)

def coefficients(a,s,q,y,train):
    x=a[train]
    mu=x.mean(0)
    scale=np.maximum(1.,x.std(0))
    u=(x-mu)/scale
    d=(x-s[train])/scale
    target=y[train]-q[train]
    n=len(x)
    f=np.linalg.solve((u.T@u+d.T@d)/n+.1*np.eye(u.shape[1]),u.T@target/n)
    return f,mu,scale

def fit(a,s,q,y,train,ev):
    f,mu,scale=coefficients(a,s,q,y,train)
    return np.clip(q[ev]+.5*((a[ev]-mu)/scale)@f,0,1)

def check():
    x=np.tile([[1.,1],[-1.,-1],[1.,-1],[-1.,1]],(10,1))
    q=np.full(len(x),.5)
    y=.5+(x[:,0]+x[:,1])/4
    train=np.arange(len(x))<32
    ev=~train
    np.testing.assert_allclose(fit(x,x,q,y,train,ev),tr.fit(x,q,y,train,ev))
    shifted=x.copy(); shifted[:,0]*=-1
    old,*_=coefficients(x,x,q,y,train)
    new,*_=coefficients(x,shifted,q,y,train)
    assert 0<new[0]<old[0] and new[1]==old[1]
    y2=y.copy(); y2[ev]=1-y[ev]
    np.testing.assert_array_equal(fit(x,shifted,q,y,train,ev),fit(x,shifted,q,y2,train,ev))
    times=np.arange(48)*tr.H1
    p=np.exp(np.cumsum(np.sin(np.arange(48))*.004))
    o=times[[40]]
    a,ok=tr.take(times,p,o,tr.H1,24)
    p[41:]*=30
    b,ok2=tr.take(times,p*2,o,tr.H1,24)
    assert ok.all() and ok2.all()
    np.testing.assert_array_equal(word(a),word(b))

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    cuts=[tr.take(ht,hx[:,3],t-tr.DAY-lag*tr.H1,tr.H1,24) for lag in (0,1,7)]
    a,s,l=(word(x) for x,_ in cuts)
    ok=np.logical_and.reduce([k for _,k in cuts])
    modes=dict(unpenalized=a,cross=s,lag=l)
    pred={k:q.copy() for k in ("base",*modes)}
    adj=np.zeros(len(t),bool)
    m=tr.month(t)
    for d in np.unique(m):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in modes.items():
            pred[key][ev]=fit(a,z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                view_rms={key:float(np.sqrt(np.mean((a[adj]-z[adj])**2))) for key,z in modes.items()},
                repairs_damages=repair,
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
