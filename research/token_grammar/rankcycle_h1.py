"""H1-649: permutation cycle types conditioned on Kendall distance."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="ea9d78ad7e2966759b863ebf0a5e77f5fe03d483"
from itertools import permutations
BASE=np.array([64,16,4,1])
def tables():
    groups={};count=np.full(256,-1);type_=np.zeros((256,2));w=np.arange(256)
    for p in permutations(range(4)):
        ix=int(p@BASE);c=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        large=0
        for i in range(4):
            q=p[i];n=1
            while q!=i:n+=1;q=p[q]
            large+=n>=3
        type_[ix]=[sum(p[i]==i for i in range(4))/4,large/4]
        count[ix]=c;groups.setdefault(c,[]).append(ix)
    for keys in groups.values():w[keys]=np.roll(keys,-1)
    np.testing.assert_equal(count,count[w]);assert len(np.unique(w))==256
    return count,type_,w
N,W,R=tables()
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    body=np.round(cl-op,12).reshape(-1,4,4)
    wick=np.round((np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)))/np.maximum(hi-lo,1e-14),12).reshape(-1,4,4)
    amp=abs(body)
    order=np.argsort(amp,axis=2,kind="stable")
    rw=np.argsort(np.argsort(wick,axis=2,kind="stable"),axis=2,kind="stable")
    perm=np.take_along_axis(rw,order,axis=2); ix=perm@BASE
    agg=np.sign(np.round(cl[:,3::4]-op[:,::4],12))
    tie=(np.diff(np.sort(wick,axis=2),axis=2)==0).any(2)|(np.diff(np.sort(amp,axis=2),axis=2)==0).any(2)
    m=np.c_[N[ix]/6,agg,tie.mean(1)]
    def f(t):
        short,long=t[:,:,0],t[:,:,1]
        return np.c_[short.mean(1),long.mean(1),(long*agg).mean(1),long[:,-1]]
    return m,f(W[ix]),f(W[R[ix]]),tie
def check():
    a=np.array([2,0,1,3])@BASE;b=np.array([1,0,3,2])@BASE
    assert N[a]==N[b]==2 and W[a,1]==.75 and W[b,1]==0.
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);g=x.copy();g[55:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,ties=encode(x)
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
      groups_with_ties=int(ties[adj].sum()),groups_total=int(ties[adj].size),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
