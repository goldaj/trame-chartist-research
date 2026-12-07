"""Elastic template distances with constrained time warping."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.tropical_d1 import norm,margins,PERM
DAY=tr.DAY
PROTOCOL="dfca4e8d904141feb77d1012351f5c715ea854ee"

R=np.linspace(0,1,25)
TRI=1-np.abs(2*R-1)
PATTERNS=np.array([R,-R,-TRI,TRI])

def dtw(x,y,band=4):
    a=np.full((26,len(x)),np.inf)
    a[0]=0
    for i in range(1,26):
        b=np.full_like(a,np.inf)
        for j in range(max(1,i-band),min(25,i+band)+1):
            b[j]=abs(x[:,i-1]-y[j-1])+np.minimum(np.minimum(a[j-1],a[j]),b[j-1])
        a=b
    return a[25]/25

def timing(x,band):
    p=np.c_[np.zeros(len(x)),np.cumsum(x,axis=1)]
    f=abs(p).max(1,keepdims=True)
    p=np.round(np.divide(p,f,out=np.zeros_like(p),where=f>0),12)
    return np.column_stack([dtw(p,y,band) for y in PATTERNS])

def check():
    tr.check()
    u=np.r_[np.zeros(12),np.ones(13)]
    v=np.r_[np.zeros(15),np.ones(10)][None,:]
    assert dtw(v,u,4)[0]==0 and dtw(v,u,0)[0]>0
    x=np.arange(1,25)[None,:]
    np.testing.assert_array_equal(timing(x,4),timing(17*x,4))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    a=norm(a)
    obs=dict(fixed=timing(a,0),cross=timing(a,4),shift=timing(a[:,PERM],4))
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
