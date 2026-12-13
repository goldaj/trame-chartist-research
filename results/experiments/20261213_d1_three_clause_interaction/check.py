from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

x=Path("daily39/private_predictions.npz"); assert sha256(x.read_bytes()).hexdigest()==REF
d=np.load(x); t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
end=t-tr.DAY-tr.H1
u,ok=gather(ht,h,end)
def signs(x):
    o,h,l,c,v=np.moveaxis(x,-1,0)
    returns=np.log(c/o)
    wick=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),h-l,where=h!=l,out=np.zeros_like(o))
    return np.sign(np.column_stack((returns[:,:8].sum(1),wick[:,8:16].sum(1),(np.sign(returns[:,16:])*v[:,16:]).sum(1))))
from itertools import product
def basis(s):
    a,b,c=s.T
    return np.column_stack((a,b,c,a*b,b*c,a*c))
def residual(f,y,mask):
    b=np.column_stack((np.ones(len(f)),f))
    coef=np.linalg.lstsq(b[mask],y[mask],rcond=None)[0]
    return y-b@coef
z=np.array(list(product((-1,1),repeat=3)))
assert np.allclose(residual(basis(z),z.prod(1),np.ones(len(z),bool)),z.prod(1))
v,ok2=gather(ht,h,end-7*tr.DAY)
ok&=ok2
clauses=signs(u)
f=basis(clauses)
raw=clauses.prod(1)
lag=signs(v)[:,0]*clauses[:,1]*clauses[:,2]
pred={k:q.copy() for k in ("base","pairs","triple","lag")}
m=tr.month(t);adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff);ev=ok&(m==j)
    if train.sum()<90 or not ev.any():continue
    adj|=ev
    g={"pairs":f,"triple":np.column_stack((f,residual(f,raw,train))),"lag":np.column_stack((f,residual(f,lag,train)))}
    for name,vv in g.items():pred[name][ev]=tr.fit(vv,q,y,train,ev)
    yp=y.copy();yp[ev]=~yp[ev]
    assert np.array_equal(pred["triple"][ev],tr.fit(g["triple"],q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
print("clauses_zero",np.sum(clauses[adj]==0,axis=0),"triples_changed",int((raw[adj]!=lag[adj]).sum()))
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,triple_ci={k:np.quantile(boot["triple"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="triple"})))
