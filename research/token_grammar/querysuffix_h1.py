"""H1-626: retrieve local causal successors by soft query matching."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="cb30dbf53b21c627b751cd0efd28fbd93029cd0f"
def attention(v):
    q=v[:,-1];key=v[:,:6];value=v[:,1:7]
    d=((q[:,None]-key)**2).sum(2)
    w=np.exp(-4*(d-d.min(1,keepdims=True)))
    w/=w.sum(1,keepdims=True)
    uniform=value.mean(1)
    f=(w[:,:,None]*value).sum(1)
    z=(w[:,:,None]*np.roll(value,1,1)).sum(1)
    return np.c_[q,uniform],f,z,uniform,1/(w**2).sum(1)
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    def sums(v):return np.round(v,12).reshape(-1,8,2).sum(2)
    rg=sums(hi-lo);den=np.maximum(rg,1e-14)
    b=sums(cl-op)/den
    w=sums((hi-np.maximum(op,cl))-(np.minimum(op,cl)-lo))/den
    s=rg/np.maximum(rg.sum(1,keepdims=True),1e-14)
    return attention(np.stack((b,w,s),2))
def check():
    x=np.zeros((1,8,3));x[0,0,0]=1;x[0,1,0]=.5;x[0,7,0]=1
    m,f,g,u,e=attention(x)
    assert e[0]<6 and abs(f[0,0]-g[0,0])>.1
    np.testing.assert_equal(m[:,3:],u)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u,e=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,uniform=np.c_[m,u])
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
      median_effective_keys=float(np.median(e[adj])),min_effective_keys=float(e[adj].min()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
