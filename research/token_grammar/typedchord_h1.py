"""H1-519: parent endpoints give a role to the center of a three-letter chord."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="5386219ffc7fe1979bf84042301945a44568594d"
def pack(a,b,c):
    same=(a==c)&(a!=0)
    rep=a*same*(a==b);opp=a*same*(a*b<0);quiet=a*same*(b==0)
    return np.c_[rep.mean(1),opp.mean(1),quiet.mean(1),opp[:,-1]],same
def semantic(a):
    s=np.sign(np.round(a[:,1:,3]-a[:,1:,0],12)).reshape(-1,5,3)
    x,y,z=np.moveaxis(s,-1,0);m=np.c_[s.mean(1),z[:,-1]]
    v,k=pack(x,y,z);w,_=pack(x,np.roll(y,2,axis=1),z)
    return m,v,w,np.c_[(k*x).mean(1),k.mean(1)],k
def check():
    a=np.ones((1,5));c=a.copy();b=np.array([[1,0,1,1,-1.]])
    z,k=pack(a,b,c)
    np.testing.assert_equal(z,[[.6,.2,.2,1.]])
    t=np.roll(b,2,axis=1);assert b.mean()==t.mean() and np.any(z!=pack(a,t,c)[0])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all()
    for u,v in zip(semantic(f),semantic(y)):np.testing.assert_equal(u,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,w,l,acc=semantic(a)
    obs=dict(cross=np.c_[m,z],shift=np.c_[m,w],parent=np.c_[m,l],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      parent_rate=float(acc[adj].mean()),different_center_words=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      decisions_child_vs_parent=int(((pred["cross"]>p)!=(pred["parent"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
