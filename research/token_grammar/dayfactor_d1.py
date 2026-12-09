"""D1-704: factor tomorrow's return into two separately forecast halves."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="5e23a1b8c64954d933fe20884a3de484b6d4b71a"
def divide(x,y):
    return np.divide(x,y,out=np.zeros_like(x),where=y>1e-14)
def feature(x):
    r=np.diff(np.log(x),axis=1).reshape(-1,6,12)
    total=abs(r).sum((1,2))/3
    mass=abs(r).sum(2);net=r.sum(2)
    a=np.stack([divide(net,total[:,None]),divide(mass-abs(net),mass),np.sign(r).mean(2)],2)
    return a[:,::2].reshape(-1,9),a[:,1::2].reshape(-1,9),total
def learn(x,y,train,ev):
    a=x[train];m=a.mean(0);s=np.maximum(1.,a.std(0));u=(a-m)/s
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-y[train].mean())/len(u))
    return y[train].mean()+((x[ev]-m)/s)@f
def check():
    t=np.arange(100)*tr.H1;x=np.arange(100)+10;o=t[[80]]
    a,b=gather(t,x,o,73);x[81:]*=10;c,d=gather(t,x,o,73)
    assert b.all() and d.all();np.testing.assert_equal(feature(a),feature(c))
    a=np.arange(30,dtype=float);v=np.c_[a,a%3];y=np.sin(a);z=np.cos(a)
    k=a<20;h=~k
    np.testing.assert_allclose(learn(v,y+z,k,h),learn(v,y,k,h)+learn(v,z,k,h),atol=1e-12)
def points(t,x,where):
    j=np.minimum(np.searchsorted(t,where),len(t)-1)
    return np.log(x[j]),t[j]==where
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read('H1',folder,tr.H1);end=t-tr.DAY
    x,ok=gather(ht,hx[:,3],end,73);a,b,scale=feature(x);joined=np.c_[a,b]
    v0,z0=points(ht,hx[:,3],end);v1,z1=points(ht,hx[:,3],end+tr.DAY//2);v2,z2=points(ht,hx[:,3],t)
    ok&=z0&z1&z2
    r1=divide(v1-v0,scale);r2=divide(v2-v1,scale);rt=r1+r2
    label_disagreement=int(np.sum(ok&((v2>v0)!=y)))
    assert not label_disagreement
    pred={k:q.copy() for k in ('base','cross','swapped','full','factor_full')}; adj=np.zeros(len(t),bool);mo=tr.month(t)
    pp1=np.zeros(len(t));pp2=np.zeros(len(t));equal=0.
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        fit=lambda x,y:learn(x,y,train,ev)
        f1=fit(a,r1);f2=fit(b,r2);g=fit(joined,rt);ff=fit(joined,r1)+fit(joined,r2)
        pp1[ev]=f1;pp2[ev]=f2
        equal=max(equal,float(abs(g-ff).max()))
        assert equal<1e-12 and t[train].max()<t[ev].min()
        for kn,v in dict(cross=f1+f2, swapped=fit(a,r2)+fit(b,r1),full=g,factor_full=ff).items():
            pred[kn][ev]=np.clip(q[ev]+.15*np.tanh(v),0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      label_disagreement=label_disagreement,max_equal_design_error=equal,
      auxiliary_mae=[float(abs(pp1[adj]-r1[adj]).mean()),float(abs(pp2[adj]-r2[adj]).mean())],
      sum_mae=float(abs(pp1[adj]+pp2[adj]-rt[adj]).mean()),
      changed_vs_cross={k:int(np.sum((w>p)!=(pred['cross']>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


