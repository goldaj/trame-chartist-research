"""H1-658: dictionary similarity compares temporal transport and flat mass."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a13a3cd0c0b9c374058ef0976282c2ba32929174"
P=np.zeros((16,2,4))
for i in range(8):P[i,i//4,i%4]=1
for d in (1,2):
    for i in range(4):
        k=4+4*d+i
        P[k,0,i]=P[k,1,(i+d)%4]=.5
PERM=np.array([0,2,1,3])
def distances(f,p,cum):
    if cum:f,p=np.cumsum(f,axis=-1),np.cumsum(p,axis=-1)
    return abs(f[:,None]-p[None,:]).sum((2,3))/4
def token(b):
    pos=np.maximum(b,0).reshape(-1,4,2).sum(2)
    neg=np.maximum(-b,0).reshape(-1,4,2).sum(2)
    f=np.stack([pos,neg],axis=1)
    return f/np.maximum(f.sum((1,2),keepdims=True),1e-14)
def encode(x):
    b=np.round(x[:,-8:,3]-x[:,-8:,0],12)
    f=token(b)
    return f.reshape(-1,8),np.exp(-distances(f,P,True)),np.exp(-distances(f,P,False)),np.exp(-distances(f[:,:,PERM],P[:,:,PERM],True))
def check():
    assert len(np.unique(P.reshape(16,8),axis=0))==16
    assert np.diag(distances(P,P,True)).max()==0
    assert distances(P[[1,3]],P[[0]],False).ravel().tolist()==[.5,.5]
    assert distances(P[[1,3]],P[[0]],True).ravel().tolist()==[.25,.75]
    b=np.array([[0,1,-2,3,3,2,-1,0.]])
    np.testing.assert_equal(token(b),token(7*b))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u=encode(x)
    obs=dict(cross=np.c_[m,f],flat=np.c_[m,r],margins=m,swapped=np.c_[m,u])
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
      prototype_count=16,different_chronology=int((f[adj]!=u[adj]).any(1).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_flat=int(((pred["cross"]>p)!=(pred["flat"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
