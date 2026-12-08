from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar import ordinalquota_d1 as ordq
PROTOCOL="45c3e906812bfffe5eb42ea67c05e6165f253a8b"
def groupweight(loss):
    s=np.exp(16*(loss-loss.max()))
    return s/s.sum()
def fit(x,groups,q,y,train,ev,adv):
    a=x[train]; mu=a.mean(0); scale=np.maximum(1.,a.std(0))
    u=(a-mu)/scale;v=(x[ev]-mu)/scale;r=y[train]-q[train]
    g=groups[train]>np.median(groups[train])
    n=np.bincount(g.astype(int),minlength=2)
    if n.min()==0:return tr.fit(x,q,y,train,ev)
    w=np.array([.5,.5]);betas=[]
    for _ in range(8 if adv else 1):
        wt=(w/n)[g.astype(int)]
        beta=np.linalg.solve((u.T*wt)@u+.1*np.eye(u.shape[1]),u.T@(wt*r))
        betas.append(beta)
        err=(r-u@beta)**2
        w=groupweight(np.array([err[~g].mean(),err[g].mean()]))
    return np.clip(q[ev]+.5*v@np.mean(betas,axis=0),0,1)
def check():
    ordq.check()
    np.testing.assert_array_equal(groupweight(np.array([.2,.2])),[.5,.5])
    assert groupweight(np.array([.2,.4]))[1]>.5
    x=np.arange(30,dtype=float).reshape(10,3);q=np.full(10,.5);y=np.arange(10)%2
    trn=np.arange(10)<8;ev=~trn
    before=fit(x,x[:,0],q,y,trn,ev,True)
    y[-1]^=1
    np.testing.assert_equal(before,fit(x,x[:,0],q,y,trn,ev,True))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,f=ordq.encode(a)
    obs=dict(cross=np.c_[m,z],equal=np.c_[m,z],ridge=np.c_[m,z],fixed_adv=np.c_[m,f],fixed_equal=np.c_[m,f],fixed_ridge=np.c_[m,f])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():
            pred[kn][ev]=tr.fit(x,q,y,train,ev) if kn.endswith("ridge") else fit(x,m[:,1],q,y,train,ev,kn in ("cross","fixed_adv"))
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      representation_sha256=sha256(Path(ordq.__file__).read_bytes()).hexdigest(),
      decisions_vs_equal=int(((pred["cross"]>p)!=(pred["equal"]>p)).sum()),
      decisions_vs_ridge=int(((pred["cross"]>p)!=(pred["ridge"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
