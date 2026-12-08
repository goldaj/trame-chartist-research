from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from sklearn.tree import DecisionTreeRegressor
from sklearn import __version__ as sklearn_version
from research.token_grammar.wickfalsefriend_d1 import encode,check as check_source
PROTOCOL="ead7276625a6f7997eda7661dd7184063f329714"
def fit(x,q,y,train,ev,depth):
    a=x[train];b=x[ev]
    r=y[train]-q[train]
    v=np.zeros(len(b));out={}
    for s in range(1,9):
        tree=DecisionTreeRegressor(max_depth=depth,min_samples_leaf=32,random_state=20261208+s)
        tree.fit(a,r)
        r-=tree.predict(a)/8
        v+=tree.predict(b)/8
        if s in (2,8):out[s]=np.clip(q[ev]+.5*v,0,1)
    return out
def check():
    check_source()
    x=np.tile([[0,0],[1,1],[0,1],[1,0]],(128,1));y=np.tile([0.,.2,1.,1.],128)
    train=np.arange(len(y))<400;q=np.full(len(y),.5)
    a=fit(x,q,y,train,~train,1);b=fit(x,q,y,train,~train,3)
    assert (a[8]!=b[8]).any()
    y[~train]=1-y[~train];c=fit(x,q,y,train,~train,3)
    for k in b:np.testing.assert_equal(b[k],c[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    x=np.c_[m,z]
    pred={k:q.copy() for k in ("base","cross","tree1s2","tree1s8","tree3s2","ridge")}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
        for depth in (1,3):
            for steps,v in fit(x,q,y,train,ev,depth).items():
                name="cross" if depth==3 and steps==8 else f"tree{depth}s{steps}"
                pred[name][ev]=v
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      sklearn=sklearn_version,numpy=np.__version__,h1_sha256=tr.SOURCE,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),
      decisions_vs_shallow=int(((pred["cross"]>p)!=(pred["tree1s8"]>p)).sum()),
      decisions_vs_short=int(((pred["cross"]>p)!=(pred["tree3s2"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
