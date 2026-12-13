from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import jointletter_h1 as j
from research.token_grammar import triscope as tr
PINS=("2f9c0abe31143c0649ba88a0b6e139ebc222b8d96680cc0d5843fdb474537a0b",
"bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3",
"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
def direct(y,ctx,n,train,e,prior):
    ct=np.bincount(ctx[train],minlength=n)
    pos=np.bincount(ctx[train],weights=y[train],minlength=n)
    k=ctx[e]
    return (pos[k]+10*prior)/(ct[k]+10)
assert sha256(Path(j.__file__).read_bytes()).hexdigest()==PINS[0]
d=Path("exotic54/private_predictions.npz"); assert sha256(d.read_bytes()).hexdigest()==PINS[2]
dt=np.load(d); t,y,p,q=[dt[x] for x in ("t","y","prior","cut")]
j.check()
ht,x=j.read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,x=ht[:i],x[:i]
assert sha256(ht.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()==PINS[1]
assert len(t)==43800 and t.max()<tr.END
words,known=j.encode(ht,x[:,3],x[:,4])
k=np.minimum(np.searchsorted(ht,t),len(ht)-1);ks=np.maximum(k[:,None]-np.arange(5),0)
ok=(k>=4)&known[ks].all(1)&(ht[ks]==t[:,None]-np.arange(5)*tr.H1).all(1)
l=words[ks];z=l[:,0]; assert np.array_equal(y[ok],z[ok]>=6)
full=l[:,2]*10+l[:,1];old=l[:,4]*10+l[:,3]
price=(l[:,2]//2)*5+l[:,1]//2; sign=(l[:,2]>=6).astype(int)*2+(l[:,1]>=6)
pred={k:q.copy() for k in ("base","full","price","sign_only","hierarchical","lag")}
m=tr.month(t); adj=np.zeros(len(t),bool); herr=0.
for d in np.unique(m):
    st=int(d.astype("datetime64[s]").astype(int))
    train=ok&(t<st-20*tr.H1);ev=ok&(m==d)
    if train.sum()<720 or not ev.any():continue
    adj|=ev
    u=(y[train].sum()+4)/(train.sum()+10)
    b,a=j.dist(z,full,train,ev,100)
    zfull=direct(y,full,100,train,ev,u)
    herr=max(herr,float(np.max(abs(a[:,6:].sum(1)-zfull))))
    assert abs(b[6:].sum()-u)<1e-14 and herr<1e-14
    zp=direct(y,price,25,train,ev,u)
    for k0,sel in dict(full=zfull,price=zp,sign_only=direct(y,sign,4,train,ev,u),
      hierarchical=direct(y,full,100,train,ev,zp),lag=direct(y,old,100,train,ev,zp)).items():
        pred[k0][ev]=np.clip(q[ev]+.5*(sel-u),0,1)
    yy=y.copy();yy[~train]=1-yy[~train]
    assert np.array_equal(zfull,direct(yy,full,100,train,ev,u))
old=np.load("exotic435/a/private_predictions.npz")
assert np.allclose(old["cross"],pred["full"],rtol=0,atol=2e-15)
assert np.allclose(old["price"],pred["price"],rtol=0,atol=2e-15)
assert np.array_equal(adj,old["adjustable"])
base=(q>p)==y
changes={k:[int(((v>p)==y)[~base].sum()),int(((v>p)!=y)[base].sum())] for k,v in pred.items()}
p2={("cross" if k=="hierarchical" else k):v for k,v in pred.items()}
print(json.dumps(dict(identity=herr,adjusted=int(adj.sum()),repairs_damages=changes,summary=j.summary(t,y,p,p2))))
