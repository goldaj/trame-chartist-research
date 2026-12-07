"""Temporal transport of normalized price movement and volume."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read
DAY=tr.DAY
PROTOCOL="628e427f63412749b2b753e209e545890af64314"

from research.token_grammar.massferry_d1 import check, desc

def batched(r,v):
    return np.concatenate([desc(a,b) for a,b in zip(np.array_split(r,24),np.array_split(v,24))])

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    h,z=read("H1",folder,3600)
    want=t[:,None]-3600-3600*np.arange(24,-1,-1)
    ix=np.minimum(np.searchsorted(h,want),len(h)-1)
    ok=(h[ix]==want).all(1)
    q0=z[ix]
    rr=np.round(np.log(q0[:,1:,3]/q0[:,:-1,3]),12)
    vv=q0[:,1:,4]
    perm=np.random.default_rng(276).permuted(vv,axis=1)
    obs=dict(uniform=batched(rr,np.ones_like(vv)),cross=batched(rr,vv),shift=batched(rr,perm))
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*3600)
        ev=ok&(m==k)
        if trn.sum()<720 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,ess=float(np.count_nonzero(vv[ok]==0)/vv[ok].size),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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
