"""H1-631: coarse wick and fine ordinal close compose a clause."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="12f1752d6a5d02c8fc10ce9725a3ec367aef2a17"
def fields(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    o=op[:,::4];c=cl[:,3::4]
    b=np.round(cl-op,12).reshape(-1,4,4)
    h=hi.reshape(-1,4,4).max(2);l=lo.reshape(-1,4,4).min(2)
    s=np.sign(np.round(c-o,12))
    w=np.round((h-np.maximum(o,c))-(np.minimum(o,c)-l),12)/np.maximum(np.round(h-l,12),1e-14)
    e=b.sum(2)/np.maximum(abs(b).sum(2),1e-14)
    rank=np.sign(np.sign(np.round(c[:,:,None]-cl.reshape(-1,4,4)[:,:,:3],12)).sum(2))
    return s,e,w,rank
def encode(x):
    s,e,w,k=fields(x)
    def link(z):return np.c_[(z*w).mean(1),(z*e).mean(1),(z*s).mean(1)]
    return np.c_[s,e,w,k],link(k),link(np.roll(k,1,1))
def check():
    x=np.zeros((2,16,4));x[:,:,3]=np.tile([1,2,3,4],4)
    x[:,:,1]=5;x[:,:,2]=-1
    x[1,2,1]=13
    s,e,w,k=fields(x)
    np.testing.assert_equal(k[0],k[1]);assert w[0,0]!=w[1,0]
    x[1,4:]*=30
    for a,b in zip((s,e,w,k),fields(x)):np.testing.assert_equal(a[:,:1],b[:,:1])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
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
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      relation_nonzero=int((f[adj]!=0).any(1).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
