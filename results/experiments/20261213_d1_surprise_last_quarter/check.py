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
c=Path("exotic54/private_predictions.npz")
assert sha256(c.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
a=np.load(c)
ht,hp,hy=[a[k] for k in ("t","cut","y")]
assert np.all(np.diff(ht)>0) and ht.max()<tr.END
wanted=t[:,None]-tr.DAY+np.arange(-24,0)[None,:]*tr.H1
i=np.minimum(np.searchsorted(ht,wanted),len(ht)-1)
ok=(ht[i]==wanted).all(1)
assert np.all(ht[i[ok]]<t[ok,None]-tr.DAY)
obs,pro=hy[i],hp[i]
g0=np.column_stack((obs.reshape(-1,4,6).mean(2),pro.reshape(-1,4,6).mean(2)))
def shape(o,r):
    e=o-r
    ind=np.argsort(-abs(e),axis=1,kind="stable")[:,:2]
    selected=np.take_along_axis(e,ind,axis=1)
    masses=abs(selected).sum(1)
    return np.column_stack(((abs(selected)*(ind>=12)).sum(1),selected.sum(1)))/np.maximum(masses[:,None],1e-12)
g1=shape(obs,pro)
g2=shape(obs,np.roll(pro,6,axis=1))
fo=np.zeros((1,24));fo[0,0]=fo[0,2]=1
fp=np.zeros((1,24));fp[0,18]=fp[0,20]=1
assert (shape(fo,fp)!=shape(fo,np.roll(fp,6,axis=1))).any()
diff=obs-pro
place=np.broadcast_to(np.arange(24),diff.shape).copy()
for row_labels,r in zip(obs,place):
    for start in (0,12):
        for label in (False,True):
            inds=np.flatnonzero(row_labels[start:start+12]==label)+start
            r[inds]=inds[::-1]
assert np.array_equal(np.take_along_axis(obs,place,axis=1),obs)
assert np.allclose((np.take_along_axis(diff,place,axis=1)**2).sum(1),(diff**2).sum(1))
ix=np.argsort(-abs(diff),axis=1,kind="stable")[:,:2]
to=np.take_along_axis(place,ix,axis=1)
assert np.array_equal(ix>=12,to>=12)
a=abs(np.take_along_axis(diff,ix,axis=1))
def share(ix):
    return ((ix>=18)*a).sum(1)/np.maximum(a.sum(1),1e-12)
g0=np.column_stack((g0,g1))
g1,g2=share(ix),share(to)
pred={k:q.copy() for k in ("base","margins","real","matched")}
m=tr.month(t);adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff);ev=ok&(m==j)
    if train.sum()<90 or not ev.any():continue
    adj|=ev
    g={"margins":g0,"real":np.column_stack((g0,g1)),"matched":np.column_stack((g0,g2))}
    for name,vv in g.items():pred[name][ev]=tr.fit(vv,q,y,train,ev)
    yp=y.copy();yp[ev]=~yp[ev]
    assert np.array_equal(pred["real"][ev],tr.fit(g["real"],q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
print("changed",int((abs(g1[adj]-g2[adj])>1e-12).sum()))
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,real_ci={k:np.quantile(boot["real"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="real"})))
