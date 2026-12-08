"""H1-517: fixed-token nonlinear decoder capacity-by-duration matrix."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.motifband_h1 import token
PROTOCOL="4101157e4c35cb2ba96788761d1bf57746bb4aae"
def activation(u):
    return u+.25*u**3
def fit(x,q,y,train,ev,width):
    a=x[train];mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd;v=(x[ev]-mu)/sd
    target=y[train]-q[train]
    w=np.random.default_rng(20261208).normal(0,.3,(16,u.shape[1]))[:width].T.copy()
    b=np.zeros(width);out=[]
    for step in range(1,21):
        z=u@w;h=activation(z);err=(h@b-target)/len(u)
        dw=u.T@(err[:,None]*b*(1+.75*z*z))+.01*w;db=h.T@err+.01*b
        w-=.2*dw;b-=.2*db
        if step in (5,20):
            pred=np.clip(q[ev]+.5*(activation(v@w)@b),0,1)
            assert np.isfinite(pred).all()
            out.append(pred)
    return out
def check():
    from research.token_grammar.motifband_h1 import check as tcheck
    tcheck()
    x=np.tile(np.linspace(-1,1,80),2)[:,None]
    p=np.full(160,.5);y=(x[:,0]>0).astype(float);trn=np.arange(160)<80
    np.testing.assert_equal(activation(np.array([-2.,0,2.])),[-4.,0,4.])
    z=fit(x,p,y,trn,~trn,16)
    assert np.mean((y[~trn]-z[1])**2)<np.mean((y[~trn]-z[0])**2)
    y[~trn]=1-y[~trn];np.testing.assert_equal(z,fit(x,p,y,trn,~trn,16))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);x=token(a)
    pred={k:q.copy() for k in ("base","cross","w4_s5","w4_s20","w16_s5","ridge")};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        pred["w4_s5"][ev],pred["w4_s20"][ev]=fit(x,q,y,train,ev,4)
        pred["w16_s5"][ev],pred["cross"][ev]=fit(x,q,y,train,ev,16)
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      token_code_sha256=sha256(Path("research/token_grammar/motifband_h1.py").read_bytes()).hexdigest(),
      parameter_counts={"w4":20,"w16":80},total_steps_per_fold=40,
      decisions_duration={k:int(((pred[a]>p)!=(pred[b]>p)).sum()) for k,a,b in (("w4","w4_s5","w4_s20"),("w16","w16_s5","cross"))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
