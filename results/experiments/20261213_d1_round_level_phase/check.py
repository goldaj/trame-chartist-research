from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def encode(u):
    cell=np.floor(u)
    pos=u[:,1:]-cell[:,1:]
    cross=np.diff(cell,axis=1)
    dist=np.minimum(pos,1-pos)
    return np.column_stack((2*pos[:,-1]-1,(pos>=.5).mean(1),
           (cross!=0).mean(1),np.clip(cell[:,-1]-cell[:,0],-4,4)/4,
           np.sign(cross).mean(1),dist[:,-1]-dist.mean(1)))

u=np.array([[.25,.25,.375,.625,1.125]])
assert np.array_equal(encode(u),encode(u+3))
assert not np.array_equal(encode(u),encode(u+.5))
x=Path("daily39/private_predictions.npz"); assert sha256(x.read_bytes()).hexdigest()==REF
d=np.load(x); t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
end=t-tr.DAY-tr.H1
u,ok=gather(ht,h,end)
o=u[:,0,0]
assert (o>0).all() and (end<t).all()
s=10.**(np.floor(np.log10(o))-1)
b=np.column_stack((o,u[:,:,3]))/s[:,None]
g={k:encode(b-phase) for k,phase in (("round",0),("quarter",.25),("minus_quarter",-.25),("half",.5))}
g["own_open"]=encode(b-b[:,:1])
pred={k:q.copy() for k in ("base",*g)}
m=tr.month(t); adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff);ev=ok&(m==j)
    if train.sum()<90 or not ev.any(): continue
    adj|=ev
    for name,z in g.items():
        pred[name][ev]=tr.fit(z,q,y,train,ev)
    yp=y.copy();yp[ev]=~yp[ev]
    assert np.array_equal(pred["round"][ev],tr.fit(g["round"],q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,round_ci={k:np.quantile(boot["round"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="round"})))
