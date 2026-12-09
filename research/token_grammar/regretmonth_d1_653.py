"""D1-653: monthly weights on incremental vs raw error."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="2598eb9433bee60c3fce88ba36c84304a986b94e"
def fields(x):
    g=word(x).reshape(-1,2,4,4)
    return np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
def solve(u,y,ix,style):
    counts=np.bincount(ix);n=len(counts)
    logits=np.zeros(n);cap=np.log(4)
    for k in range(8 if style in ("cross","raw") else 1):
        wg=np.exp(logits);wg/=wg.sum();w=wg[ix]/counts[ix]
        assert np.isclose(w.sum(),1.)
        f=np.linalg.solve(u.T@(w[:,None]*u)+.1*np.eye(u.shape[1]),u.T@(w*y))
        if k==7 or style=="equal":break
        e=(y-.5*u@f)**2
        if style=="cross":e=e-y*y
        g=np.bincount(ix,weights=e)/counts
        logits=np.clip(logits+20*(g-g.mean()),-cap,cap)
    return f,float(wg.max())
def one(x,q,y,trn,ev,mo,style):
    a=x[trn];mu=a.mean(0);scale=np.maximum(1.,a.std(0))
    u=(a-mu)/scale;v=(x[ev]-mu)/scale
    _,ix=np.unique(mo[trn],return_inverse=True)
    f,w=solve(u,y[trn]-q[trn],ix,style)
    return np.clip(q[ev]+.5*v@f,0,1),w
def check():
    u=np.array([[1.],[-1.],[1.],[-1.]])
    z=np.array([.92,-.92,-.42,.42]);ix=np.array([0,0,1,1])
    f,e=solve(u,z,ix,"equal");g,n=solve(u,z,ix,"cross")
    assert e==.5 and n>.5 and g[0]<f[0]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x);keys=("cross","raw","equal");con={k:[] for k in keys}
    pred={k:q.copy() for k in ("base","ordinary",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        pred["ordinary"][ev]=tr.fit(fs,q,y,train,ev)
        for k in keys:
            pred[k][ev],mx=one(fs,q,y,train,ev,mo,k);con[k].append(mx)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            peak_month_weight={k:dict(median=float(np.median(v)),maximum=max(v)) for k,v in con.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

