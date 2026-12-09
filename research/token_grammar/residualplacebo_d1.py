"""D1-700: shifted label-residual negative controls."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary,bars
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.reflectmix_d1 import daily_window,fields,solver

PROTOCOL="016f237f3ed8db8618807c862a1cbaba835f36b2"
PARENT="3811ab6f79f34676d3c4b8ef2a28f15f1f21c8afc5b646d2a8bf07df801ce3e4"
def simultaneous(t,y,p,pred):
    month=tr.month(t);m=np.unique(month);g=np.stack([month==k for k in m]).astype(int)
    z=np.stack([pred[k]>p for k in pred],1).astype(int);up=y.astype(bool);dn=~up
    A=g[:,up]@z[up];B=g[:,dn]@(1-z[dn]);u=g[:,up].sum(1);d=g[:,dn].sum(1)
    actual=.5*(A.sum(0)/u.sum()+B.sum(0)/d.sum())
    rng=np.random.default_rng(700);idx=rng.integers(len(m),size=(2000,len(m)))
    b=.5*(A[idx].sum(1)/u[idx].sum(1,keepdims=True)+B[idx].sum(1)/d[idx].sum(1,keepdims=True))
    out={}
    for ctrl in ("cross","base"):
        j=list(pred).index(ctrl);diff=b-b[:,j,None]
        out[ctrl]={k:dict(delta=float(actual[i]-actual[j]),lower95=float(np.quantile(diff[:,i],.05)),
            lower_bonferroni=float(np.quantile(diff[:,i],.05/8))) for i,k in enumerate(pred) if k.startswith("bit")}
    return out
def run(out):
    from research.token_grammar import reflectmix_d1 as parent
    assert sha256(Path(parent.__file__).read_bytes()).hexdigest()==PARENT
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);dt,dx=bars(ht,hx,tr.DAY,tr.H1)
    w,ok=daily_window(dt,dx,t-tr.DAY);x=fields(word(w))
    pred={k:q.copy() for k in ("base","cross",*(f"bit{i}" for i in range(8)))}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        pred["cross"][ev]=tr.fit(x,q,y,train,ev)
        a,e=x[train],y[train]-q[train]
        for j in range(8):
            ee=np.roll(e,7*(j+1));np.testing.assert_equal(np.sort(e),np.sort(ee))
            mu,s,f=solver(a,ee,np.ones(len(e)))
            pred[f"bit{j}"][ev]=np.clip(q[ev]+.5*((x[ev]-mu)/s)@f,0,1)
    prev=np.load("daily699/a/private_predictions.npz")
    for k,v in (("t",t),("y",y),("prior",p),("adjustable",adj)):np.testing.assert_equal(v,prev[k])
    np.testing.assert_equal(pred["cross"]>p,prev["natural"]>p)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      parent_implementation_sha256=PARENT,h1_sha256=tr.SOURCE,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),matched=simultaneous(t,y,p,pred),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
