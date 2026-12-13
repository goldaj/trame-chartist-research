from collections import defaultdict
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def sig(x,b):
    return x[-1]-x[0],tuple(sorted((j-i)//b for i,j in combinations(x,2)))
def tri(x):
    return sum(sorted((b-a,c-b))==[1,3] for a,b,c in combinations(x,3))
A=(0,1,4,10,12,17);B=(0,1,8,11,13,17)
assert sig(A,1)==sig(B,1) and tri(A)!=tri(B)
sigs={b:defaultdict(list) for b in (1,2)}
for w in combinations(range(1,18),5):
    x=(0,*w);v=tri(x)
    for b in sigs:sigs[b][sig(x,b)].append(v)
def catalog(u):
    r=np.round(np.abs(np.log(u[:,3]/u[:,0])),14)
    if (r>0).sum()<6:return None
    return tuple(sorted(np.argsort(-r,kind="stable")[:6].tolist()))
assert catalog(np.ones((18,5))) is None
probe=np.tile([1.,2.,.5,1.1,4.],(18,1))
probe[:,3]=np.linspace(1.,2.,18)
assert catalog(probe)==catalog(probe*23.)
d=Path("daily39/private_predictions.npz")
assert sha256(d.read_bytes()).hexdigest()==REF
z=np.load(d); t,y,p,q=[z[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
u,ok=gather(ht,h,t-tr.DAY-tr.H1)
pats=[catalog(v[-18:]) if keep else None for v,keep in zip(u,ok)]
y=y.astype(bool)
pool=sigs[2]
rng=np.random.default_rng(20261207)
raw=np.zeros((len(t),12)); res=np.zeros(len(t)); null=np.zeros(len(t))
ok=np.array([v is not None for v in pats])
for i,v in enumerate(pats):
    if v is None:continue
    span,hist=sig(v,2)
    a=pool[(span,hist)]
    mu=float(np.mean(a))
    raw[i,:2]=[span/17,mu]
    raw[i,2:11]=np.bincount(hist,minlength=9)/15
    raw[i,11]=len(set(a))>1
    res[i]=tri(v)-mu
    null[i]=rng.choice(a)-mu
    if len(set(a))==1:assert res[i]==null[i]==0
g={"pairs":raw,"triplet":np.column_stack((raw,res)),"pseudo":np.column_stack((raw,null)),"no_bins":raw[:,:2]}
pred={k:q.copy() for k in ("base",*g)}
m=tr.month(t);adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff);ev=ok&(m==j)
    if train.sum()<90 or not ev.any():continue
    adj|=ev
    for name,v in g.items():pred[name][ev]=tr.fit(v,q,y,train,ev)
    yp=y.copy();yp[ev]=~yp[ev]
    assert np.array_equal(tr.fit(g["triplet"],q,yp,train,ev),pred["triplet"][ev])
assert all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
import json
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,triplet_ci={k:np.quantile(boot["triplet"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="triplet"})))
