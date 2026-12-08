"""H1-639: causal short-circuit versus accumulated conjunction."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="0068cd0efe0e2eb9aa22ae2dab874d7263d1345e"
def parse(e,f,both):
    x=np.zeros(len(e),bool);y=x.copy()
    stop=np.zeros_like(e);dual=stop.copy()
    for i,(a,b) in enumerate(zip(e.T,f.T)):
        x|=a;y|=b
        z=x&y
        stop[:,i]=np.where(both,z,x|y)
        dual[:,i]=z&stop[:,i]
        x&=~stop[:,i];y&=~stop[:,i]
    return stop,dual
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12)
    w=np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12)
    bs=np.where(b[:,:4].sum(1)>=0,1,-1)
    ws=np.where(w[:,:4].sum(1)>=0,1,-1)
    e=np.sign(b[:,4:12])==bs[:,None];f=np.sign(w[:,4:12])==ws[:,None]
    s=np.sign(b[:,4:12]);both=bs==ws
    m=np.c_[e.mean(1),f.mean(1),bs,ws,b[:,12:].sum(1)/np.maximum(abs(b[:,12:]).sum(1),1e-14)]
    def marks(stop,dual):
        i=np.where(stop,np.arange(8),-1).max(1)
        return np.c_[stop.mean(1),(7-i)/8,(stop*s).mean(1),dual.mean(1)]
    a,u=parse(e,f,both);z,v=parse(e,np.roll(f,1,1),both)
    return m,marks(a,u),marks(z,v),marks(*parse(e,f,np.zeros(len(e),bool))),marks(*parse(e,f,np.ones(len(e),bool))),a,both
def check():
    e=np.array([[False,True,False,False]]);f=np.array([[False,False,True,False]])
    a,u=parse(e,f,np.array([True]));b,v=parse(e,f,np.array([False]))
    assert np.flatnonzero(a[0]).tolist()==[2] and np.flatnonzero(u[0]).tolist()==[2]
    assert np.flatnonzero(b[0]).tolist()==[1,2] and not v.any()
    e[:,3:]=True;f[:,3:]=True
    np.testing.assert_equal(parse(e,f,np.array([True]))[0][:,:3],a[:,:3])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u,v,ends,route_diff=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,either=np.c_[m,u],both=np.c_[m,v])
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
      require_conjunction=int(route_diff[adj].sum()),closed=int(ends[adj].sum()),open_tail=int((~ends[adj,-1]).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
