"""Cross SHOCKLEASE features with a tiny deterministic residual tree."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import shocklease_d1 as sh
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary

PROTOCOL="06c1ad040d257714e99cd5163fd9bb7c499b41d4"

def tree(x,r,depth=2):
    if not depth or len(r)<100:
        return float(r.mean())
    baseline=np.square(r-r.mean()).sum()
    best=(0.,None)
    for col in range(x.shape[1]):
        for cut in np.unique(np.quantile(x[:,col],[.25,.5,.75])):
            l=x[:,col]<=cut
            if min(l.sum(),(~l).sum())<50: continue
            gain=baseline-np.square(r[l]-r[l].mean()).sum()-np.square(r[~l]-r[~l].mean()).sum()
            if gain>best[0]+1e-12: best=(gain,(col,float(cut),l))
    if best[1] is None: return float(r.mean())
    c,k,l=best[1]
    return (c,k,tree(x[l],r[l],depth-1),tree(x[~l],r[~l],depth-1))

def predict(t,x):
    if not isinstance(t,tuple): return np.full(len(x),t)
    c,k,left,right=t
    l=x[:,c]<=k
    v=np.empty(len(x))
    v[l]=predict(left,x[l]); v[~l]=predict(right,x[~l])
    return v

def leaves(t):
    return 1 if not isinstance(t,tuple) else leaves(t[2])+leaves(t[3])

def check():
    x=np.repeat([[0,0],[0,1],[1,0],[1,1]],64,axis=0)
    y=x[:,0]*(1+2*x[:,1])
    t=tree(x,y)
    np.testing.assert_array_equal(y,predict(t,x))
    assert leaves(t)==3 and leaves(tree(x[:90],y[:90]))==1
    sh.check()

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.DAY-2*tr.H1,tr.H1,22)
    z=sh.features(a);idx=np.arange(16)
    marg=np.c_[(z<0).mean(1),(z>0).mean(1),z.sum(1)/16,np.mean(z*idx,axis=1)/15,
               a.sum(1)/np.maximum(abs(a).sum(1),1e-14)]
    x=np.c_[marg,sh.pack(z,False)[0]]
    obs=(("cross","ridge_pairs",x),("tree_margins","ridge_margins",marg))
    pred={k:q.copy() for k in ("base",*(k for a in obs for k in a[:2]))}
    nleaves={"cross":[],"tree_margins":[]};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        r=y[train]-q[train]
        for tree_k,ridge_k,s in obs:
            m=tree(s[train],r)
            nleaves[tree_k].append(leaves(m))
            pred[tree_k][ev]=np.clip(q[ev]+.5*(predict(m,s[ev])-r.mean()),0,1)
            pred[ridge_k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    original=np.load("daily339/a/private_predictions.npz")
    for a,b in (("t","t"),("y","y"),("prior","prior")):
        np.testing.assert_array_equal({"t":t,"y":y,"prior":p}[a], original[b])
    np.testing.assert_array_equal(pred["ridge_pairs"],original["cross"])
    np.testing.assert_array_equal(pred["ridge_margins"],original["margins"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                ridge_repro_exact=True,leaves_distribution={k:dict(zip(*[a.tolist() for a in np.unique(v,return_counts=True)])) for k,v in nleaves.items()},
                pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
