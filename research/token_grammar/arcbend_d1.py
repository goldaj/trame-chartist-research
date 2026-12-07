"""Discrete signed curvature on the return trajectory."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.tropical_d1 import norm,margins,PERM
DAY=tr.DAY
PROTOCOL="a95588f8f19278c7623fda8ac370dd315a92c48d"

def bend(x):
    d=np.arctan(np.diff(x,n=2,axis=1))/np.pi
    w=np.abs(d).sum(1)
    core=x[:,1:-1]
    f=lambda m: np.divide((d*m).sum(1),w,out=np.zeros(len(d)),where=w>0)
    return np.c_[d.mean(1),np.abs(d).mean(1),f(core>0),f(core<0)]

def check():
    tr.check()
    a=np.r_[np.ones(12),-np.ones(12)][None,:]
    b=np.tile([1,-1],12)[None,:]
    np.testing.assert_array_equal(margins(a),margins(b))
    assert bend(a)[0,1]<bend(b)[0,1]
    np.testing.assert_array_equal(bend(norm(a)),bend(norm(a*11)))
    np.testing.assert_array_equal(bend(np.zeros((1,24))),np.zeros((1,4)))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    a=norm(a)
    obs=dict(margins=margins(a),cross=bend(a),shift=bend(a[:,PERM]))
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
