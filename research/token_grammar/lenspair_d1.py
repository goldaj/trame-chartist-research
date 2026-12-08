"""D1-429: distinguish a staircase from the slope inside its steps."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="d1118b561c0189fe247ee6b8983908f43d0eacaa"
def clause(u,v):
    a=u*v<0
    return np.c_[a.mean(1),(a*np.sign(u)*np.minimum(abs(u),abs(v))).mean(1),u[:,-1]*v[:,-1]]
def fit_token(a):
    s=a.reshape(-1,4,4);den=np.maximum(np.ptp(a,axis=1,keepdims=True),1e-14)
    x=np.round((s@np.array([-1.5,-.5,.5,1.5]))/5/den,12)
    d=np.round(np.diff(s.mean(2),axis=1)/4/den,12);u=x[:,1:]
    m=np.c_[u.mean(1),d.mean(1),u[:,-1],d[:,-1]]
    return m,clause(u,d),clause(np.roll(u,1,axis=1),d),clause(x[:,:-1],d)
def check():
    a=(5*np.arange(4)[:,None]-np.arange(4)[None,:]).reshape(1,-1)
    m,x,_,_=fit_token(a)
    assert x[0,0]==1 and x[0,1]<0;np.testing.assert_equal(fit_token(a+250)[1],x)
    u=np.array([[1.,-1.,1.]]);d=np.array([[1.,-1.,1.]])
    assert np.any(clause(u,d)!=clause(np.roll(u,1,axis=1),d))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,z,w,l=fit_token(a[:,:,3])
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],previous=np.c_[m,l],margins=m)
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
      opposite_per_pair={k:float(v[adj,0].mean()) for k,v in (("current",z),("rotate",w),("previous",l))},
      opposite_all_three=int((z[adj,0]==1).sum()),different_words_vs_rotation=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
