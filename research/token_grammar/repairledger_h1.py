"""Exact minimum prefix repair budget, and independent timing of those repairs."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="165e3103236be48a8e505a9de18ac5dc687e0eea"
def fix(s):
    z=np.zeros_like(s,dtype=bool);h=np.zeros(len(s))
    for i in range(s.shape[1]):
        h+=s[:,i];z[:,i]=h<0;h+=2*z[:,i];assert (h>=0).all()
    deepest=np.maximum(-np.cumsum(s,axis=1).min(1),0).astype(int)
    np.testing.assert_equal(z.sum(1),(deepest+1)//2)
    return deepest,z
def stamps(z,w):
    t=np.arange(z.shape[1]);a=np.where(z,t,16).min(1)
    # max over present positions; absent words keep a distinct sentinel.
    b=np.where(z.any(1),np.where(z,t,-1).max(1),16)
    return np.c_[a/16,b/16,(z*w).sum(1)/np.maximum(w.sum(1),1e-14)]
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1);y=np.round(cl-op,12);s=np.sign(y);w=abs(y)
    a,f=fix(s);b,g=fix(-s);u=np.roll(f,5,axis=1);v=np.roll(g,5,axis=1)
    np.testing.assert_equal(f.sum(1),u.sum(1));np.testing.assert_equal(g.sum(1),v.sum(1))
    m=np.c_[s.mean(1),s[:,-1],a/16,b/16]
    return m,np.c_[stamps(f,w),stamps(g,w)],np.c_[stamps(u,w),stamps(v,w)]
def check():
    a=np.zeros((2,16));a[:,:4]=[[-1,1,1,-1],[1,-1,-1,1]]
    d,z=fix(a);assert d.tolist()==[1,1] and np.flatnonzero(z[0]).tolist()==[0] and np.flatnonzero(z[1]).tolist()==[2]
    np.testing.assert_equal(fix(a[:,:3])[1],z[:,:3])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      edited_any=int((m[adj,2:]!=0).any(1).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

