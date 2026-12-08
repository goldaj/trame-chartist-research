"""H1-642: recover original ternary phase modulo unique rotations."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="42c6b95916a988a8be8c812c468b9923faf8b3d3"
from research.token_grammar.necklacephase_h1 import necklace,U,check as prior_check
def harmonic(k):
    m=k.sum(1)
    phases=U[(np.arange(8)[None,:]*m[:,None])%8]
    return np.round((phases*k[:,:,None]).sum(1)/m[:,None],14)
def recover(a,p,m):
    period=8//m
    phase=np.angle(p[:,0]+p[:,1]*1j)/(2*np.pi)
    j=np.rint(phase*period).astype(int)%period
    return np.take_along_axis(a,(np.arange(8)[None,:]+j[:,None])%8,axis=1)
def encode(x):
    b=np.sign(np.round(x[:,:,3]-x[:,:,0],12)).astype(int)
    a,i,k,p=necklace(b[:,8:]);m=k.sum(1)
    f=harmonic(k);f[m==1]=p[m==1]
    d=(b[:,:8]>0).sum(1)
    shifted=np.take_along_axis(k,(np.arange(8)[None,:]+d[:,None])%8,axis=1)
    w=harmonic(shifted);w[m==1]=p[m==1]
    np.testing.assert_equal(recover(a,f,m),b[:,8:])
    return np.c_[a,b[:,:8].mean(1)],f,w,U[i],p,m
def check():
    prior_check()
    x=np.array(np.unravel_index(np.arange(3**8),[3]*8)).T-1
    a,i,k,p=necklace(x);m=k.sum(1);f=harmonic(k)
    np.testing.assert_equal(recover(a,f,m),x)
    assert len(np.unique(np.c_[a,f],axis=0))==len(x)
    r=np.array([[-1,1]*4,[1,-1]*4])
    a,_,k,p=necklace(r)
    np.testing.assert_equal(a[0],a[1]);assert np.all(p==0)
    np.testing.assert_equal(harmonic(k),np.array([[1.,0.],[-1.,0.]]))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);g=x.copy();g[55:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u,fund,count=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,first=np.c_[m,u],fundamental=np.c_[m,fund])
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
      ambiguous_anchors=int((count[adj]>1).sum()),
      anchors={str(k):int((count[adj]==k).sum()) for k in (1,2,4,8)},
      different_vs_fundamental=int((f[adj]!=fund[adj]).any(1).sum()),
      decisions_vs_fundamental=int(((pred['cross']>p)!=(pred['fundamental']>p)).sum()),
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
