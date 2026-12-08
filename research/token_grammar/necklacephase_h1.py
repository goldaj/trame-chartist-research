"""H1-641: canonical necklace and phase ambiguity."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="af2813525c6e7c73e9046000eb7829fd53a5f7b6"
ANG=np.arange(8)*np.pi/4
U=np.c_[np.cos(ANG),np.sin(ANG)]
def necklace(x):
    rs=np.stack([np.roll(x,k,1) for k in range(8)],axis=1)
    ids=(rs+1)@(3**np.arange(7,-1,-1))
    first=ids.argmin(1)
    keep=ids==ids.min(1,keepdims=True)
    canonical=rs[np.arange(len(x)),first]
    idx=(np.arange(8)[None,:]+first[:,None])%8
    np.testing.assert_equal(np.take_along_axis(canonical,idx,axis=1),x)
    phase=np.round((keep@U)/keep.sum(1,keepdims=True),14)
    return canonical,first,keep,phase
def encode(x):
    b=np.sign(np.round(x[:,:,3]-x[:,:,0],12)).astype(int)
    a,i,k,p=necklace(b[:,8:])
    # Shift different windows by different amounts to avoid a fixed orthogonal alias.
    d=(b[:,:8]>0).sum(1)
    v=necklace(np.take_along_axis(b[:,8:],(np.arange(8)[None,:]-d[:,None])%8,axis=1))[-1]
    return np.c_[a,b[:,:8].mean(1)],p,v,U[i],k
def check():
    x=np.array([[-1,1]*4,[-1,0,0,1,1,1,0,0]])
    a,i,k,p=necklace(x);b,j,v,q=necklace(np.roll(x,1,1))
    np.testing.assert_equal(a,b);assert k.sum(1).tolist()==[4,1]
    np.testing.assert_allclose(p[0],0.,atol=1e-14)
    np.testing.assert_allclose(q[:,0]+1j*q[:,1],(p[:,0]+1j*p[:,1])*np.exp(-1j*np.pi/4),atol=1e-13)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);g=x.copy();g[55:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u,anchors=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,first=np.c_[m,u])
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
      ambiguous_anchors=int((anchors[adj].sum(1)>1).sum()),
      different_vs_first=int((f[adj]!=np.round(u[adj],14)).any(1).sum()),
      decisions_vs_first=int(((pred['cross']>p)!=(pred['first']>p)).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
