"""Hierarchical categorical fallback on four-hour tokens for D1."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.casebook_h1 import symbols,combine
from research.token_grammar.priceecho_h1 import source as hourly_source,check as check_source
from research.token_grammar.wickchoir import read,summary
P="6cfb2de5c78e041cd2b7e3c9e9948e8872436aed"
def rescale(a):
    x=a.reshape(-1,4,4,4)
    return np.stack((x[:,:,0,0],x[:,:,:,1].max(2),x[:,:,:,2].min(2),x[:,:,-1,3]),axis=2)
def lookup(code,train,ev,res):
    n=np.bincount(code[train],minlength=27)
    s=np.bincount(code[train],weights=res,minlength=27)
    return n[code[ev]],.5*(s/np.maximum(n,1)-res.mean())[code[ev]]
def blend(n,e,base):
    w=n/(n+25.)
    return w*e+(1-w)*base
def check():
    check_source()
    a=np.log(np.tile([10.,14.,9.,11.],(1,16,1)))
    np.testing.assert_equal(rescale(a),a[:,:4])
    np.testing.assert_equal(blend(np.array([0,25]),np.array([.5,.5]),np.array([.25,.25])),[.25,.375])
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,ok=hourly_source(t,x,o-2*tr.H1);x[54:]*=2
    g,good=hourly_source(t,x,o-2*tr.H1)
    assert ok.all() and good.all();np.testing.assert_equal(symbols(rescale(f)),symbols(rescale(g)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=hourly_source(ht,hx,t-tr.DAY-2*tr.H1)
    g,w,z,_=symbols(rescale(a));j=combine(g,w,z)
    pred={k:q.copy() for k in ("base","cross","hard","margins")}
    mo=tr.month(t);adj=np.zeros(len(t),bool);counts=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev;r=(y-q)[train];n,e=lookup(j,train,ev,r);counts.extend(n.tolist())
        marg=[]
        for c in (g,w,z):
            c_,v_=lookup(c,train,ev,r)
            marg.append(np.where(c_>=25,v_,0.))
        m0=np.mean(marg,axis=0)
        for k,v in dict(cross=blend(n,e,m0),hard=np.where(n>=25,e,0),margins=m0).items():
            pred[k][ev]=np.clip(q[ev]+v,0,1)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    n=np.asarray(counts)
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      states=len(np.unique(j[adj])),joint_at_least_25=int((n>=25).sum()),joint_zero=int((n==0).sum()),
      mean_joint_weight=float(np.mean(n/(n+25.))),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
