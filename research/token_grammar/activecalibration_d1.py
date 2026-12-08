"""D1-503: causally weight mutually sparse monthly forecast corrections."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.disagreementparts_d1 import C
from research.token_grammar.wickchoir import summary
P="965a67ed5eb983cc9bac13a1d6658d3b7db476cd"
def train(y,b,v,mask,train,minimum=60):
    m=mask[:,train]
    n=m.sum(1)
    gain=(m*((b[train]-y[train])**2-(v[:,train]-y[train])**2)).sum(1)/(n+100)
    return n>=minimum,.001+np.maximum(gain,0)
def blend(b,v,mask,w):
    a=mask*w[:,None];s=a.sum(0)
    d=(a*(v-b)).sum(0)/np.where(s>0,s,1.)
    return np.clip(b+.5*d,0,1)
def check():
    y=np.array([1.,0.,1.]);b=np.full(3,.5);v=np.array([[.9,.9,.9],[.1,.1,.1]])
    m=np.array([[1,0,1],[1,1,1]],bool);s=np.array([1,1,0],bool)
    e,w=train(y,b,v,m,s,2);assert e.tolist()==[False,True] and w[0]>w[1]
    y[2]=0.;ee,ww=train(y,b,v,m,s,2);np.testing.assert_equal(e,ee);np.testing.assert_equal(w,ww)
    assert blend(b,v,np.zeros_like(m),w).tolist()==b.tolist()
def run(out):
    check();paths=[Path(f"daily{k}/a")/("private_2.npz" if k==499 else "private_predictions.npz") for k in C]
    pins={};a=[]
    for p in paths:
        pins[str(p)]=sha256(p.read_bytes()).hexdigest()
        with np.load(p) as d:a.append({k:d[k] for k in ("t","y","prior","base","cross","adjustable")})
    for d in a[1:]:
        for k in ("t","y","prior","base"):assert d[k].tobytes()==a[0][k].tobytes()
    t,y,p,b=(a[0][k] for k in ("t","y","prior","base"))
    assert len(t)==1826 and t.max()<tr.END
    v=np.stack([d["cross"] for d in a]);active=np.stack([d["adjustable"] for d in a])
    np.testing.assert_equal(v[~active],np.broadcast_to(b,v.shape)[~active])
    pred={k:b.copy() for k in ("base","cross","uniform","inverse")}
    mo=tr.month(t);support=np.zeros(len(t),bool);vary=0
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        ix=t<start-20*tr.DAY;ev=mo==m
        if not ix.any():continue
        ok,w=train(y,b,v,active,ix)
        if not ok.any():continue
        m=active[:,ev]&ok[:,None]
        support[ev]=m.any(0)
        order=np.argsort(w[ok],kind="stable")
        inv=w.copy();tmp=w[ok].copy();tmp[order]=tmp[order[::-1]];inv[ok]=tmp
        vary+=int(np.sum((m.sum(0)>1)))
        for k,z in (("cross",w),("uniform",np.ones(len(w))),("inverse",inv)):
            pred[k][ev]=blend(b[ev],v[:,ev],m,z)
    assert support.any() and all(np.array_equal(z[~support],b[~support]) for z in pred.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=pins,n_adjusted=int(support.sum()),multiactive=vary,
      decisions_vs_uniform=int(((pred["cross"]>p)!=(pred["uniform"]>p)).sum()),
      decisions_vs_inverse=int(((pred["cross"]>p)!=(pred["inverse"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=support,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
