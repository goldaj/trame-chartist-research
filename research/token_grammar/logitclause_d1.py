from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="eade596e5bf852fc2000d0ef7ce65b49de0a8e7a"
from research.token_grammar.parsebreadth_d1 import encode,check as check_parse
def sigmoid(s):return np.exp(-np.logaddexp(0,-s))
def logit(p):
    p=np.clip(p,1e-6,1-1e-6);return np.log(p)-np.log1p(-p)
def solve(x,p,y):
    base=logit(p);w=np.zeros(x.shape[1]);eye=.1*np.eye(x.shape[1])
    def loss(w0):
        s=base+x@w0
        return float(np.mean(np.logaddexp(0,s)-y*s)+.05*w0@w0)
    hist=[]
    for _ in range(10):
        z=sigmoid(base+x@w);d=z*(1-z)
        g=x.T@(z-y)/len(x)+.1*w
        h=x.T@(d[:,None]*x)/len(x)+eye
        step=np.linalg.solve(h,g);v=loss(w)
        for k in range(11):
            candidate=w-step*(.5**k)
            if loss(candidate)<=v+1e-14:
                w=candidate;break
        hist.append(w.copy())
    return hist[0],hist[-1]
def check():
    check_parse()
    x=np.arange(20).reshape(-1,1)/20
    a,b=solve(np.zeros_like(x),np.full(20,.5),np.arange(20)>9)
    assert a[0]==b[0]==0
    a,b=solve(x,np.full(20,.5),np.arange(20)>9)
    assert b[0]>0
    np.testing.assert_allclose(sigmoid(logit(np.array([.2,.7]))),[.2,.7],atol=1e-14)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    x=np.c_[m,z];obs=("cross","step1","ridge")
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        a0=x[train];mu=a0.mean(0);sd=np.maximum(1,a0.std(0));u=(a0-mu)/sd;v=(x[ev]-mu)/sd
        step,full=solve(u,q[train],y[train])
        pred["cross"][ev]=sigmoid(logit(q[ev])+.5*v@full)
        pred["step1"][ev]=sigmoid(logit(q[ev])+.5*v@step)
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)

    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      decisions_vs_step1=int(((pred["cross"]>p)!=(pred["step1"]>p)).sum()),
      decisions_vs_ridge=int(((pred["cross"]>p)!=(pred["ridge"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
