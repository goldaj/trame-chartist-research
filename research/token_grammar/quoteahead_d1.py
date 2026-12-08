"""D1-584: prequential next-token probabilities and a separate return-direction experiment."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.quoteparse_d1 import encode,check as check_encoder
PROTOCOL="a625d4024982858d17ca69a0c93ee1e264547750"
def estimates(current,future,train,ev):
    h=np.bincount(future[train],minlength=3)+1
    global_p=h/h.sum()
    obs=np.bincount(current[train]*3+future[train],minlength=9).reshape(3,3)
    by=(obs+5*global_p)/(obs.sum(1,keepdims=True)+5)
    return by[current[ev]],np.broadcast_to(global_p,(ev.sum(),3))
def check():
    check_encoder()
    w=np.array([0,0,1,1,0,2]);v=np.array([0,0,1,1,2,2])
    train=np.array([1,1,1,1,0,0],bool);ev=~train
    a,b=estimates(w,v,train,ev);np.testing.assert_allclose(a.sum(1),[1,1])
    np.testing.assert_array_equal(a[1],b[1]);assert a[0,0]>b[0,0]
    v[ev]=1
    for p,q in zip(estimates(w,v,train,ev),(a,b)):np.testing.assert_array_equal(p,q)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    nxt,ok2=source(ht,hx,t-2*tr.H1)
    assert ok.all() and ok2.all() and t.max()-2*tr.H1<tr.END
    m,fields,*_=encode(x);_,future,*_=encode(nxt)
    c=np.rint(fields[:,0]*8/3).astype(int);z=np.rint(future[:,0]*8/3).astype(int)
    assert c.min()>=0 and c.max()<=2 and z.min()>=0 and z.max()<=2
    mo=tr.month(t);folds=[];adj=np.zeros(len(t),bool);pc=np.full((len(t),3),1/3);pg=pc.copy()
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=t<start-20*tr.DAY;ev=mo==month
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()+20*tr.DAY<start
        pc[ev],pg[ev]=estimates(c,z,train,ev)
        adj|=ev;folds.append((train,ev))
    pred={k:q.copy() for k in ("base","cross","pool","quote")}
    w=np.c_[m,fields]
    for train,ev in folds:
        for kn,v in (("cross",np.c_[w,pc[:,1:]]),("pool",np.c_[w,pg[:,1:]]),("quote",w)):
            pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def aux(v):
        a=v[adj];true=z[adj];guess=a.argmax(1)
        return dict(accuracy=float((guess==true).mean()),log_loss_bits=float(-np.log2(a[np.arange(len(a)),true]).mean()),
                    counts_true_row_guess_col=np.bincount(true*3+guess,minlength=9).reshape(3,3).tolist())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary={"context":aux(pc),"pool":aux(pg)},
      changed_vs_pooled=int(((pred["cross"]>p)!=(pred["pool"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
