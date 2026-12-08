"""D1-626: sign agreement of lower and upper expectile corrections."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="78b0407020f5e3b3a16fffedc9beffafd2e0e4b7"
def fields(x):
    b,w=x.transpose(1,0,2)
    return np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            w.mean(1),abs(w).mean(1),w[:,-4:].mean(1),abs(w[:,-4:]).mean(1),
            (b[:,1:]*b[:,:-1]<0).mean(1),(w[:,1:]*w[:,:-1]<0).mean(1),
            (b*w).mean(1),(b[:,:-1]*w[:,1:]).mean(1)]
def fit(x,r,train,ev):
    a=x[train];y=r[train];mu=a.mean(0);s=np.maximum(1,a.std(0));a=(a-mu)/s
    f=(x[ev]-mu)/s
    def solve(w):
        return np.linalg.solve((a.T*w)@a/len(a)+.1*np.eye(x.shape[1]),a.T@(w*y)/len(a))
    base=solve(np.ones(len(a)));out=[]
    for tau in (.25,.75):
        v=base
        for _ in range(10):
            w=np.where(y-a@v>=0,2*tau,2*(1-tau))
            v=solve(w)
        out.append(f@v)
    return out
def check():
    x=np.arange(4).astype(float).reshape(-1,1);y=np.array([0.,0.,1.,0.])
    train=np.array([True,True,True,False]);ev=~train
    a,b=fit(x,y,train,ev);assert 0<a[0]<b[0]
    v=y.copy();v[ev]*=-1;v[ev]+=1
    np.testing.assert_equal(fit(x,v,train,ev),(a,b))
    t=np.arange(80)*tr.H1;q=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,q,o);g=q.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(word(f)),fields(word(g)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);x=fields(word(i))
    keys=("cross","mid","ridge")
    pred={k:q.copy() for k in ("base",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t);passn=0;unordered=0
    for mth in np.unique(mo):
        start=int(mth.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==mth)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        low,high=fit(x,y-q,train,ev)
        good=low*high>0;mid=(low+high)/2;passn+=int(good.sum());unordered+=int((high<low).sum())
        pred["mid"][ev]=np.clip(q[ev]+.5*mid,0,1)
        pred["cross"][ev]=np.clip(q[ev]+.5*np.where(good,mid,0),0,1)
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      same_sign=passn,unordered=unordered,
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
