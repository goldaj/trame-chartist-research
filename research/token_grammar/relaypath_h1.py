"""Chronological reachability of candle-range relays, with an ordered witness."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="17cd4e21fe54be567d51a7e5ab6df59c6a74af57"
def parse(lo,hi,s):
    n=len(s);d=np.full((n,16),16,int);z=np.zeros((n,16));edges=np.zeros(n)
    d[:,0]=0;z[:,0]=s[:,0];ix=np.arange(n)
    for j in range(1,16):
        i=np.arange(max(0,j-4),j)
        ok=(lo[:,i]<=hi[:,j:j+1])&(lo[:,j:j+1]<=hi[:,i])
        edges+=ok.sum(1)
        w=np.where(ok,d[:,i]+1,16)
        l=w.argmin(1);v=w[ix,l];reached=v<16
        d[:,j]=np.minimum(v,16)
        z[:,j]=np.where(reached,z[ix,i[l]]+s[:,j],0)
    hit=d[:,-1]<16
    f=np.c_[edges/54,(d<16).mean(1),d[:,-1]/16,hit,z[:,-1]/(d[:,-1]+1)]
    return f
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1);s=np.sign(np.round(cl-op,12))
    y=np.r_[0,np.arange(14,0,-1),15]
    f=parse(lo,hi,s);r=parse(lo[:,y],hi[:,y],s[:,y])
    m=np.c_[s.mean(1),s[:,-1],f[:,0]]
    return m,f[:,1:],r[:,1:]
def check():
    lo=np.zeros((1,16));hi=np.ones((1,16));s=np.ones((1,16))
    f=parse(lo,hi,s);lo[:,7:12]=3;hi[:,7:12]=4
    g=parse(lo,hi,s);assert f[0,2]==.25 and f[0,3] and g[0,2]==1 and not g[0,3]
    assert f[0,0]==1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r=encode(x)
    obs=dict(cross=np.c_[m,f],mirror=np.c_[m,r],margins=m)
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
      complete_paths=int(f[adj,2].sum()),mirror_complete_paths=int(r[adj,2].sum()),
      different_paths=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_mirror=int(((pred["cross"]>p)!=(pred["mirror"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
