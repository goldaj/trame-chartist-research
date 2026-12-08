"""D1-541: nonlinear, shrunken residual tables on forecast margin and grammar."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="24a7b2f64cba937a36a784dc2e2c28f65c7b2f90"
def form(b):return b.sum(1)/np.maximum(abs(b).sum(1),1e-14)
def signature(a,train):
    split=np.median(abs(a[train]))
    return 2*(a>0).astype(int)+(abs(a)>split)
def corrections(g,q,y,train,ev,k):
    n=np.bincount(g[train],minlength=k)
    s=np.bincount(g[train],weights=(y-q)[train],minlength=k)
    return np.clip(q[ev]+(s/(n+40))[g[ev]],0,1),n
def check():
    q=np.full(6,.5);y=np.array([0,1,1,1,0,1])
    g=np.array([0,0,1,1,1,0]);a=np.arange(6)<4;z=~a
    f,n=corrections(g,q,y,a,z,2);np.testing.assert_equal(n,[2,2])
    np.testing.assert_allclose(f,[.5+1/42,.5])
    y[z]=1-y[z];x,_=corrections(g,q,y,a,z,2);np.testing.assert_equal(f,x)
    e=np.arange(6,dtype=float);f=signature(e,a);e[-1]=123
    np.testing.assert_equal(f[:-1],signature(e,a)[:-1])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12);r=form(body);past=form(body[:,:8]);m=q-p
    pred={k:q.copy() for k in ("base","cross","margin","shape","stale","ridge")};adj=np.zeros(len(t),bool);mo=tr.month(t);counts=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        band=np.searchsorted(np.quantile(m[train],[1/3,2/3]),m,side="right")
        u=signature(r,train);v=signature(past,train)
        g=dict(cross=(4*band+u,12),margin=(band,3),shape=(u,4),stale=(4*band+v,12))
        for kn,(x,k) in g.items():
            pred[kn][ev],n=corrections(x,q,y,train,ev,k)
            if kn=="cross":counts.append(int((n>0).sum()))
        pred["ridge"][ev]=tr.fit(np.c_[r,m],q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      min_cells=min(counts),max_cells=max(counts),changed_vs_stale=int(((pred["cross"]>p)!=(pred["stale"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
