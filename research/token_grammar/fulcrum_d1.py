"""D1-440: prefix polarity controls a terminal crossing."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="42c1fbe05917d6ba405334370705cc8bacb5183d"
def clauses(prefix,tail,kind):
    direction=np.where(prefix.sum(1)>=0,1,-1)
    if kind=="inverse":direction=-direction
    cond=np.cumsum(tail,axis=1)*direction[:,None]<=0
    k=np.where(cond.any(1),cond.argmax(1)+1,0) if kind!="fixed" else np.full(len(tail),2)
    mask=np.arange(4)[None,:]<k[:,None]
    def rel(v):
        mass=np.abs(v).sum(1)
        return np.divide(v.sum(1),mass,out=np.zeros(len(v)),where=mass>0)
    return np.c_[k/4,rel(tail*mask),rel(tail*~mask)]
def fit_token(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    units=((cl-op)/np.maximum(hi-lo,1e-14)).reshape(-1,8,2).mean(2)
    p,u=units[:,:4],units[:,4:]
    m=np.c_[p.mean(1),u.mean(1),u[:,-1],abs(u).mean(1)]
    return m,clauses(p,u,"live"),clauses(p,u,"inverse"),clauses(p,u,"fixed")
def check():
    p=np.ones((1,4));u=np.array([[1.,-2.,1.,1.]])
    np.testing.assert_allclose(clauses(p,u,"live"),[[.5,-1/3,1]])
    np.testing.assert_allclose(clauses(p,u,"inverse"),[[.25,1,0]])
    np.testing.assert_allclose(clauses(p,p,"live"),[[0,0,1]])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
    for v,w in zip(fit_token(f),fit_token(f+11)):np.testing.assert_allclose(v,w,atol=1e-13)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,z,w,l=fit_token(a)
    obs=dict(cross=np.c_[m,z],inverse=np.c_[m,w],fixed=np.c_[m,l],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      open_fraction={k:float((v[adj,0]==0).mean()) for k,v in (("current",z),("inverse",w))},
      boundary_diff_inverse=int((z[adj,0]!=w[adj,0]).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
