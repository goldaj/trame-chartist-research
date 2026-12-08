"""H1-633: refractory accent rhythm with structured controls."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="6a7d0198ec62328964289d1627d09dc21960402e"
def refractory(a):
    keep=np.zeros_like(a,dtype=bool);blocked=np.zeros(len(a),bool)
    for j in range(a.shape[1]):
        keep[:,j]=a[:,j]&~blocked
        blocked=keep[:,j]
    return keep
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12)
    med=np.median(abs(b[:,:8]),axis=1)
    s=np.sign(b[:,8:]);a=np.abs(b[:,8:])>med[:,None]
    v=refractory(a);r=np.roll(refractory(np.roll(a,1,1)),-1,1)
    fixed=a&(np.arange(8)%2==0)
    weights=np.arange(1,9)/8
    def mark(z):return np.c_[z.mean(1),(z*s).mean(1),(z*s*weights).mean(1)]
    eff=b.sum(1)/np.maximum(abs(b).sum(1),1e-14)
    return np.c_[eff,s[:,-1],mark(a)],mark(v),mark(r),mark(fixed),a,v
def check():
    a=np.array([[1,1,0,0],[1,0,0,1]],bool)
    u=refractory(a);assert a.sum(1).tolist()==[2,2] and u.sum(1).tolist()==[1,2]
    b=a.copy();b[:,2:]=~b[:,2:]
    np.testing.assert_equal(refractory(b)[:,:2],u[:,:2])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,z,a,keep=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,fixed=np.c_[m,z])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      raw_accents=int(a[adj].sum()),accepted_accents=int(keep[adj].sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
