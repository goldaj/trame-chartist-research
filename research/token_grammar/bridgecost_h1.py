"""H1-621: associating geometric bridge costs with clause types."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="c81e3a0381f8ee9c8c35e7bd64d75f3659aa608f"
def attach(d,s):
    left=s[:,:6:2];right=s[:,1:6:2]
    return np.c_[(d*left).mean(1),(d*right).mean(1),(d*left*right).mean(1),d[:,-1]]
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    net=np.round(cl[:,1::2]-op[:,::2],12)
    high=hi.reshape(-1,8,2).max(2);low=lo.reshape(-1,8,2).min(2)
    extent=np.maximum(np.round(high-low,12),1e-14)
    s=np.sign(net);rate=abs(net)/extent
    den=np.maximum(np.round(high.max(1)-low.min(1),12),1e-14)
    l,r=low[:,:6:2],low[:,1:6:2];u,v=high[:,:6:2],high[:,1:6:2]
    d=np.maximum(np.round(np.maximum(l,r)-np.minimum(u,v),12),0)/den[:,None]
    return np.c_[s,rate,d.mean(1)],attach(d,s),attach(np.roll(d,1,1),s),d
def check():
    s=np.array([[1,1,-1,1,1,-1,1,-1]]);d=np.array([[.4,.1,0.]])
    z=np.roll(d,1,1);np.testing.assert_equal(np.sort(d),np.sort(z))
    assert np.abs(attach(d,s)-attach(z,s)).max()>.1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,z=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m)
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
      origins_with_gap=int((z[adj]>0).any(1).sum()),gap_junctions=int((z[adj]>0).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
