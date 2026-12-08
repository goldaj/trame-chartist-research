"""H1-678: paired random width and deterministic training duration."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a6723181e917d80f5dcbba6b35d814b6b40a5de5"
def word(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    span=np.round(hi-lo,12)
    w=np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12)
    b=np.round(cl-op,12)
    values=[np.divide(v,span,out=np.zeros_like(v),where=span>0) for v in (b,w)]
    return np.concatenate([r.reshape(-1,4,4).mean(2) for r in values],1)
def bank(f):
    r=np.random.default_rng(20261208)
    w=r.standard_normal((96,8))/np.sqrt(8)
    b=.5*r.standard_normal(96)
    return np.tanh(f@w.T+b)
def optim(g,h):
    rate=1/np.linalg.eigvalsh(g)[-1]
    w=np.zeros(len(h));path=[]
    for i in range(1,33):
        w+=rate*(h-g@w)
        path.append(float(.5*w@g@w-w@h))
        if i==4:n4=w.copy()
    assert np.all(np.diff(path)<=1e-12)
    return n4,w
def check():
    f=np.arange(80).reshape(10,8)/100
    np.testing.assert_array_equal(bank(f),bank(f))
    np.testing.assert_allclose(bank(f[:5]),bank(f)[:5],atol=1e-15,rtol=0)
    x,y=optim(np.diag([.25,1.]),np.array([.5,.25]))
    assert abs(y[0]-2)<abs(x[0]-2) and y[1]==.25
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);f=word(x);z=bank(f)
    xs={j:np.c_[f,z[:,:j]] for j in (24,96)}
    names={24:("smallquick","smalllong"),96:("largequick","cross")}
    pred={k:q.copy() for k in ("base","ridge",*[kn for v in names.values() for kn in v])};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in xs.items():
            w=v[train];mu=w.mean(0);w=w-mu
            g=w.T@w/len(w)+.1*np.eye(w.shape[1]);h=w.T@(y-q)[train]/len(w)
            aa,bb=optim(g,h)
            for k,coef in zip(names[kn],(aa,bb)):
                pred[k][ev]=np.clip(q[ev]+.5*((v[ev]-mu)@coef),0,1)
        pred["ridge"][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      changed_from_96x32={k:int(((pred["cross"]>p)!=(w>p)).sum()) for k,w in pred.items() if k!="cross"},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
