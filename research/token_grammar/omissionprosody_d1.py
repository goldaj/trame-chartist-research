"""Positions of leave-one-clause-out changes, fixed daily target."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="80e9128ef775ff05ffd18a64c0daae3dac927402"
def encode(v):
    total=np.round(v.sum(1),12)
    z=np.sign(v)
    f=np.sign(np.round(total[:,None]-v,12))!=np.sign(total)[:,None]
    r=np.where((v[:,0]>0)[:,None],np.roll(f,2,axis=1),f)
    np.testing.assert_equal(r.sum(1),f.sum(1))
    m=np.c_[np.sign(total),total/np.maximum(abs(v).sum(1),1e-14),z,f.mean(1)]
    return m,f,r
def clauses(x):
    return np.round((x[:,:,3]-x[:,:,0]).reshape(-1,4,4).sum(2),12)
def check():
    x,y=np.array([[4,1,-2,-1]]),np.array([[1,4,-2,-1]])
    m,f,r=encode(x);n,g,s=encode(y)
    np.testing.assert_equal(m,n);assert f[0,0] and g[0,1] and r[0,2] and s[0,3]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(clauses(f),clauses(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,f,r=encode(clauses(x))
    obs=dict(cross=np.c_[m,f],rotate=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      sensitive=int(f[adj].any(1).sum()),different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
