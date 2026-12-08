"""H1-651: diffuse training residuals in the ternary word graph."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="2600afc3a470c264cb2770d3f7346d0151411d99"
BASE=3**np.arange(7,-1,-1)
N=3**8
ALL=np.arange(N)
DIGITS=(ALL[:,None]//BASE)%3
NEAR=np.stack([ALL+(np.mod(DIGITS[:,j]+k,3)-DIGITS[:,j])*BASE[j]
               for j in range(8) for k in (1,2)],axis=1)
def smooth(v,w,steps=4):
    weights=np.repeat(w,2);weights=weights/weights.sum()
    for _ in range(steps):
        v=.5*(v+weights@v[NEAR].T)
    return v
def word(x):
    return np.sign(np.round(x[:,8:,3]-x[:,8:,0],12)).astype(int)
def check():
    z=np.zeros(N);z[0]=1;w=np.arange(1,9)
    a=smooth(z,w,1);b=smooth(z,w[::-1],1)
    assert a[1]>a[BASE[0]] and a[1]==b[BASE[0]] and np.isclose(smooth(z,w).sum(),1)
    np.testing.assert_allclose(smooth(np.ones(N),w),1)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);g=x.copy();g[55:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);s=word(x);ix=(s+1)@BASE
    weights=dict(cross=np.arange(1,9),reversed=np.arange(8,0,-1),uniform=np.ones(8))
    pred={k:q.copy() for k in ("base","exact","ridge",*weights)};adj=np.zeros(len(t),bool)
    mo=tr.month(t);unseen=0;unseen_adjusted=0
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        count=np.bincount(ix[train],minlength=N)
        totals=np.bincount(ix[train],weights=(y-q)[train],minlength=N)
        i=ix[ev];new=count[i]==0;unseen+=int(new.sum())
        pred["exact"][ev]=np.clip(q[ev]+.5*totals[i]/(1+count[i]),0,1)
        pred["ridge"][ev]=tr.fit(s,q,y,train,ev)
        for k,w in weights.items():
            res=smooth(totals,w)/(1+smooth(count,w))
            pred[k][ev]=np.clip(q[ev]+.5*res[i],0,1)
        unseen_adjusted+=int((new&(pred["cross"][ev]!=q[ev])).sum())
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      unseen=unseen,unseen_adjusted=unseen_adjusted,
      changed_vs_reversed=int(((pred["cross"]>p)!=(pred["reversed"]>p)).sum()),
      changed_vs_exact=int(((pred["cross"]>p)!=(pred["exact"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
