from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.lexicalgaps_h1 import encode,check as check_source
PROTOCOL="4b886733456dab1bc247ff2ef5b5da7fe427aa24"
def weights(y):
    f=np.bincount(y.astype(int),minlength=2)
    assert (f>0).all()
    return .5/f[y.astype(int)]
def matched(x,q,y,train,ev,w):
    a=x[train]; mu=w@a
    scale=np.maximum(1.,np.sqrt(w@((a-mu)**2)))
    a=(a-mu)/scale
    c=np.linalg.solve((a.T*w)@a+.1*np.eye(x.shape[1]),a.T@(w*(y[train]-q[train])))
    return np.clip(q[ev]+.5*((x[ev]-mu)/scale@c),0,1)
def check():
    check_source();y=np.array([0]*8+[1,1,1]);q=np.full(len(y),.5)
    x=np.arange(len(y))[:,None]*.1;trn=np.arange(len(y))<10
    w=weights(y[trn]);assert w[:8].sum()==.5 and w[8:].sum()==.5
    p=matched(x,q,y,trn,~trn,w);y[-1]=0
    np.testing.assert_equal(p,matched(x,q,y,trn,~trn,w))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    x=np.c_[m,z]
    pred={k:q.copy() for k in ("base","cross","rotate","ridge")}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        w=weights(y[train]);v=w.copy();month=mo[train]
        for k in np.unique(month):
            j=month==k;v[j]=np.roll(w[j],1)
        np.testing.assert_equal(np.sort(v),np.sort(w))
        pred["cross"][ev]=matched(x,q,y,train,ev,w)
        pred["rotate"][ev]=matched(x,q,y,train,ev,v)
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    yy=y.astype(bool)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_ridge=int(((pred["cross"]>p)!=(pred["ridge"]>p)).sum()),
      recall={k:dict(up=float(((v[yy]>p[yy])).mean()),nonup=float((v[~yy]<=p[~yy]).mean())) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
