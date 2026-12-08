"""H1-644: distinguish ordered Euler trails with fixed bigram counts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="f30bcff5393efd2c0d987470c5409fb9cfaf45d4"
BASE=3**np.arange(7,-1,-1)
def statistic(w):
    b=w.cumsum(1)-w.sum(1,keepdims=True)*np.arange(1,9)[None,:]/8
    return np.c_[b.mean(1)/8,b.argmax(1)/7,b.argmin(1)/7]
def lookup():
    words=np.array(np.unravel_index(np.arange(3**8),[3]*8)).T-1
    edges=(words[:,:-1]+1)*3+words[:,1:]+1
    counts=np.stack([(edges==i).sum(1) for i in range(9)],axis=1)
    sig=np.c_[words[:,0],words[:,-1],counts]
    _,group=np.unique(sig,return_inverse=True,axis=0)
    order=np.argsort(group,kind="stable")
    stats=statistic(words);centers=stats.copy();witness=np.arange(len(words))
    size=np.bincount(group)
    for ids in np.split(order,np.cumsum(size)[:-1]):
        centers[ids]=stats[ids].mean(0);witness[ids]=np.roll(ids,-1)
    np.testing.assert_equal(sig,sig[witness])
    assert len(np.unique(witness))==len(words) and len(stats)==6561
    return sig,(stats-centers),witness,size[group],len(size)
C,R,W,S,G=lookup()
def encode(x):
    b=np.sign(np.round(x[:,:,3]-x[:,:,0],12)).astype(int)
    ix=(b[:,8:]+1)@BASE
    return np.c_[C[ix,:2],C[ix,2:]/7,np.log2(S[ix]),b[:,:8].mean(1)],R[ix],R[W[ix]],S[ix]
def check():
    w=np.array([[0,1,0,-1,0,0,1,0],[0,-1,0,1,0,0,1,0]])
    a,b=(w+1)@BASE
    np.testing.assert_equal(C[a],C[b]);assert R[a,0]!=R[b,0]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);g=x.copy();g[55:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,sizes=encode(x)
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
      ambiguous_paths=int((sizes[adj]>1).sum()),groups=G,
      largest_group=int(S.max()),median_real_group=float(np.median(sizes[adj])),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
