from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def lyndon(x):
    out=[];i=0
    while i<len(x):
        j=i+1;k=i
        while j<len(x) and x[k]<=x[j]:
            k=i if x[k]<x[j] else k+1
            j+=1
        while i<=k:
            out.append(x[i:i+j-k])
            i+=j-k
    return tuple(out)
def describe(x,mode):
    n=len(x)
    w=lyndon(x) if mode in ("real","abstract") else tuple(x[i:i+6] for i in range(0,n,6))
    ls=[len(a) for a in w]
    return np.array([len(w)/n,max(ls)/n,ls[-1]/n,len(set(w))/n,
                     sum(v*v for v in ls)/(n*n),sum(len(z) for z in w if z[0]==2)/n])
for x0 in ((0,0,1,2,2),(1,2,0),(2,2,2,2)):
    a=lyndon(x0)
    assert lyndon(x0+(-1,1,2))[:len(a)]==a
x=Path("daily39/private_predictions.npz"); assert sha256(x.read_bytes()).hexdigest()==REF
d=np.load(x); t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
end=t-tr.DAY-tr.H1
u,ok=gather(ht,h,end)
x=np.log(u[:,-18:,3]/u[:,-18:,0])
x=np.where(x<-.001,0,np.where(x>.001,2,1))
words=[tuple(row.tolist()) for row in x]
freq=np.array([[(row==i).mean() for i in range(3)] for row in x])
g={
"real": np.column_stack((freq,[describe(w,"real") for w in words])),
"fixed":np.column_stack((freq,[describe(w,"fixed") for w in words])),
"reverse_time": np.column_stack((freq,[describe(w[::-1],"real") for w in words])),
"reverse_alphabet":np.column_stack((freq,[describe(tuple(2-v for v in w),"real") for w in words])),
"histogram":freq
}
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
    assert np.array_equal(pred["real"][ev],tr.fit(g["real"],q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,real_ci={k:np.quantile(boot["real"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="real"})))
