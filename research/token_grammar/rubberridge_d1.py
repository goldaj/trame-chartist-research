"""D1-425: residual Ridge with upweighting at the fixed directional boundary."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.motifband_h1 import token,check as check_token
PROTOCOL="6f107006fe5cfcab3787ca03c8b957767be5598f"
def fit(x,q,y,train,ev,w):
    a=x[train];u=(a-a.mean(0))/np.maximum(1.,a.std(0));v=(x[ev]-a.mean(0))/np.maximum(1.,a.std(0))
    ww=w/w.sum()
    f=np.linalg.solve(u.T@(ww[:,None]*u)+.1*np.eye(u.shape[1]),u.T@(ww*(y[train]-q[train])))
    return np.clip(q[ev]+.5*(v@f),0,1)
def check():
    check_token();x=np.arange(80)[:,None]%8/4.-1;q=np.full(80,.5)
    y=x[:,0]>0;t=np.arange(80)<50
    w=np.ones(t.sum())
    z=fit(x,q,y,t,~t,w)
    np.testing.assert_allclose(z,tr.fit(x,q,y,t,~t),atol=1e-14)
    np.testing.assert_array_equal(z,fit(x,q,y^~t,t,~t,w))
    w[:25]=4
    assert np.any(fit(x,q,y,t,~t,w)!=fit(x,q,y,t,~t,w[::-1]))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);x=token(a)
    pred={k:q.copy() for k in ("base","cross","permuted","uniform")};adj=np.zeros(len(t),bool);mo=tr.month(t);near=adj.copy()
    distance=abs(q-p)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev;h=np.median(distance[train]);near|=ev&(distance<=h)
        w=np.where(distance[train]<=h,4.,1.)
        for k,v in (("cross",w),("uniform",np.ones_like(w)),("permuted",np.random.default_rng(20261208).permutation(w))):
            pred[k][ev]=fit(x,q,y,train,ev,v)
    assert adj.any() and near.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    decisions={k:dict(repairs=int(((q>p)!=y).dot(((s>p)==y).astype(int))),harms=int(((q>p)==y).dot(((s>p)!=y).astype(int)))) for k,s in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      token_code_sha256=sha256(Path("research/token_grammar/motifband_h1.py").read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),decisions=decisions,
      pooled=summary(t,y,p,pred),near_threshold=summary(t[near],y[near],p[near],{k:v[near] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
