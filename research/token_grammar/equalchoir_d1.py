from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="73aedd2ca0eb69ff648685a23701e205402cd5b8"
from research.token_grammar.forkcost_d1 import encode, check as check_forkcost
def weights(y):
    f=np.mean(y)
    return np.where(y>0,.5/f,.5/(1-f)) if 0<f<1 else np.ones(len(y))
def fit(x,q,y,trn,ev,w):
    a=x[trn];mu=a.mean(0);sd=np.maximum(1.,a.std(0))
    u=(a-mu)/sd;v=(x[ev]-mu)/sd
    f=np.linalg.solve(u.T@(w[:,None]*u)/len(u)+.1*np.eye(u.shape[1]),
                      u.T@(w*(y[trn]-q[trn]))/len(u))
    return np.clip(q[ev]+.5*(v@f),0,1)
def check():
    check_forkcost()
    y=np.array([1,1,1,0])
    w=weights(y);assert w[y>0].sum()==w[y==0].sum()==2
    assert (weights(np.ones(4))==1).all()
    np.testing.assert_equal(np.sort(w),np.sort(np.roll(w,17)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    x=np.c_[m,z];obs=("cross","rotate","uniform")
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        wt=weights(y[train])
        for kn,w0 in zip(obs,(wt,np.roll(wt,17),np.ones(len(wt)))):
            pred[kn][ev]=fit(x,q,y,train,ev,w0)
        np.testing.assert_allclose(pred["uniform"][ev],tr.fit(x,q,y,train,ev),atol=1e-14,rtol=0)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_uniform=int(((pred["cross"]>p)!=(pred["uniform"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
