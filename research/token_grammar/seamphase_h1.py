"""H1-670: reversal consistency across four staggered views."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="375ff60e866d761f4073355b0976c18fc8745155"
def grid(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
    return np.stack([np.sign(z[:,s:s+12].reshape(-1,3,4).sum(2)) for s in range(4)],1)
def pack(w):
    f=np.stack([(w==i).mean(1) for i in (-1,0,1)],2).reshape(len(w),9)
    flip=w[:,:,:-1]*w[:,:,1:]==-1
    return f,np.c_[flip.mean(1),(w[:,:,1:]*flip).mean(1)]
def stagger(w):
    return np.stack([np.roll(w[:,:,j],j,axis=1) for j in range(3)],2)
def check():
    w=np.array([[[1,-1,1],[1,-1,1],[-1,1,-1],[-1,1,-1]]])
    f,c=pack(w);g,d=pack(stagger(w))
    np.testing.assert_equal(f,g);assert np.array_equal(c[0],[1,1,0,0]) and np.any(c!=d)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(grid(f),grid(g))
    np.testing.assert_equal(grid(f),np.ones((1,4,3),int))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);g=grid(x)
    f,c=pack(g);f2,w=pack(stagger(g));np.testing.assert_array_equal(f,f2)
    fs=dict(cross=np.c_[f,c],phase=np.c_[f,w],margins=f)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in fs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      fields_changed=int(((c!=w).any(1)&adj).sum()),full_agreement=(c[adj,:2]==1).sum(0).tolist(),
      changed_vs_phase=int(((pred["cross"]>p)!=(pred["phase"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
