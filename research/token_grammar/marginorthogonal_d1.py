"""D1-703: separate token innovations from observable TWIN confidence."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.reflectmix_d1 import daily_window,fields
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.wickchoir import read,summary,bars
PROTOCOL="a4db54d0933c9bfa1a5428da549abc40c6705e85"
def controls(q,p):
    m=q-p
    return np.c_[np.ones(len(m)),m,abs(m),m*m,p-.5]
def project(x,c,train):
    b=np.linalg.lstsq(c[train],x[train],rcond=None)[0]
    return x-c@b
def check():
    q=np.array([.5,.9,.3,.2,.4,.7]);p=np.array([.6,.6,.6,.3,.3,.4])
    c=controls(q,p);x=np.c_[c[:,1]+c[:,3],np.arange(len(q))]
    train=np.arange(len(q))<5
    a=project(x,c,train)
    np.testing.assert_allclose(a[train,0],0.,atol=1e-12)
    z=x.copy();z[~train]*=10
    np.testing.assert_equal(a[train],project(z,c,train)[train])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read('H1',folder,tr.H1);dt,dx=bars(ht,hx,tr.DAY,tr.H1)
    w,ok=daily_window(dt,dx,t-tr.DAY); x=fields(word(w)); c=controls(q,p)
    pred={k:q.copy() for k in ('base','cross','raw','confidence','joint_raw','joint_orth')}
    adj=np.zeros(len(t),bool);mo=tr.month(t);peak=0.;vtrain=[];vev=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        a=project(x,c,train)
        peak=max(peak,float(abs(c[train].T@a[train]/train.sum()).max()))
        assert peak<1e-9 and t[train].max()<t[ev].min()
        for mask,acc in ((train,vtrain),(ev,vev)):
            d=float(x[mask].var(0).sum());acc.append(float(a[mask].var(0).sum())/max(1e-12,d))
        fs=dict(cross=a,raw=x,confidence=c[:,1:],joint_raw=np.c_[x,c[:,1:]],joint_orth=np.c_[a,c[:,1:]])
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      variance_ratio_train_eval=[float(np.mean(vtrain)),float(np.mean(vev))], peak_train_projection=peak,
      changed_vs_cross={k:int(np.sum((w>p)!=(pred['cross']>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


