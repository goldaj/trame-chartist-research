"""D1-570: nested vote with the same observations and different clause boundaries."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="89783ed5cc27e8c7ee354153a47668c4ff3a4c3f"
def clause(z):
    u=np.sign(z.sum(2))
    mixed=((z==1).any(2)&(z==-1).any(2)).mean(1)
    return np.c_[np.sign(u.sum(1)),mixed,(u[:,0]-u[:,2])/2]
def parts(s):
    z=s.reshape(-1,3,3)
    return clause(z),clause(z.transpose(0,2,1))
def encode(x):
    op,hi,lo,cl=x[:,-9:,:].transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0)
    m=np.c_[np.sign(z.sum(1)),b.sum(1)/np.maximum(abs(b).sum(1),1e-14),z[:,-1],(z==1).mean(1),(z==-1).mean(1)]
    return m,*parts(z)
def check():
    a=np.array([[1,1,1,1,-1,-1,1,-1,-1],[1,1,-1,1,1,-1,1,-1,-1]])
    assert np.array_equal(np.sort(a[0]),np.sort(a[1])) and a[0,-1]==a[1,-1]
    assert parts(a)[0][:,0].tolist()==[-1,1]
    z=(np.arange(3**9)[:,None]//(3**np.arange(8,-1,-1)))%3-1
    assert len(np.unique(z,axis=0))==3**9
    for p,q in zip(parts(z),parts(-z)):
        np.testing.assert_equal(p,q*np.array([-1,1,-1]))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
    p,q=parts(z)
    return dict(words=len(z),root_order_differs=int((p[:,0]!=q[:,0]).sum()),
                root_vs_flat_differs=int((p[:,0]!=np.sign(z.sum(1))).sum()))
def run(out):
    fixtures=check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      fixtures=fixtures,root_differs_vs_transpose=int((seq[adj,0]!=shift[adj,0]).sum()),
      root_differs_vs_flat=int((seq[adj,0]!=m[adj,0]).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
