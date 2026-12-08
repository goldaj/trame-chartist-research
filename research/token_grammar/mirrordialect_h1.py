"""H1-620: share odd corrections between reflected dialects."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1f2ec3f3511c8365baed142c891ce9c4da7a6849"
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    body=np.round(cl-op,12)
    wick=np.round((hi-np.maximum(op,cl))-(np.minimum(op,cl)-lo),12)
    ra=np.maximum(np.round(hi-lo,12),0)
    s=np.sign(np.round(body[:,:8].sum(1),12))
    t=np.sign(np.round(body[:,:4].sum(1),12))
    den=np.maximum(ra[:,8:].sum(1,keepdims=True),1e-14)
    def pair(z):return z[:,8:].reshape(-1,4,2).sum(2)/den
    z=np.c_[pair(body),pair(wick)]
    amp=pair(ra);amp-=amp.mean(1,keepdims=True)
    m=np.c_[s,z]
    return m,amp*s[:,None],amp*t[:,None],np.c_[z*s[:,None],amp]
def check():
    rng=np.random.default_rng(20261208)
    op=rng.normal(size=(6,16));cl=op+rng.normal(size=op.shape)
    hi=np.maximum(op,cl)+rng.random(size=op.shape)
    lo=np.minimum(op,cl)-rng.random(size=op.shape)
    x=np.stack((op,hi,lo,cl),2)
    a,b,c,d=encode(x);e,f,g,h=encode(-x[:,:,[0,2,1,3]])
    np.testing.assert_equal(a,-e);np.testing.assert_equal(b,-f)
    np.testing.assert_equal(c,-g);np.testing.assert_equal(d,h)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,z=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,separate=np.c_[m,f,z])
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
      dialect_counts={str(s):int((m[adj,0]==s).sum()) for s in (-1,0,1)},
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
