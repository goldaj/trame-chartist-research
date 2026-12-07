"""Separation of directional movements across intraday time."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.tropical_d1 import norm,margins,PERM
DAY=tr.DAY
PROTOCOL="097e130022e5cb07663b35d61346deb4921d8209"

def shores(x):
    bars=x.reshape(-1,4,6)
    a=np.maximum(bars,0).sum(2)
    b=np.maximum(-bars,0).sum(2)
    def density(u):
        z=u.sum(1,keepdims=True)
        return np.divide(u,z,out=np.full_like(u,.25,dtype=float),where=z>0)
    p,q=density(a),density(b)
    m=.5*(p+q)
    def kl(a):
        win=(a>0)&(m>0)
        return (a*np.log2(np.divide(a,m,out=np.ones_like(a),where=win))).sum(1)
    tot=a.sum(1)+b.sum(1)
    net=np.divide(a.sum(1)-b.sum(1),tot,out=np.zeros(len(a)),where=tot>0)
    return np.c_[.5*(kl(p)+kl(q)),(p-q)@np.linspace(0,1,4),np.minimum(p,q).sum(1),net]

def check():
    tr.check()
    u=np.r_[np.ones(12),-np.ones(12)][None,:]
    v=np.tile([1,-1],12)[None,:]
    np.testing.assert_array_equal(margins(u),margins(v))
    a,b=shores(u),shores(v)
    assert a[0,0]==1 and b[0,0]==0 and a[0,1]<b[0,1]
    np.testing.assert_array_equal(a,shores(u*13))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    a=norm(a)
    obs=dict(margins=margins(a),cross=shores(a),shift=shores(a[:,PERM]))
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
