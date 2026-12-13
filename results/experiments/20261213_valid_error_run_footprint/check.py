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
ht,hp,hy,hprior=[a[k] for k in ("t","cut","y","prior")]
assert np.all(np.diff(ht)>0) and ht.max()<tr.END
wanted=t[:,None]-tr.DAY+np.arange(-24,0)[None,:]*tr.H1
i=np.minimum(np.searchsorted(ht,wanted),len(ht)-1)
ok=(ht[i]==wanted).all(1)
assert np.all(ht[i[ok]]<t[ok,None]-tr.DAY)
obs,pro=hy[i],hp[i]
g0=np.column_stack((obs.reshape(-1,4,6).mean(2),pro.reshape(-1,4,6).mean(2)))
err = np.where((pro > hprior[i]) != obs, np.where(obs,1,-1),0)
def margins(e):
    m=e.reshape(-1,2,12)
    return np.column_stack(((m!=0).sum(2),m.sum(2)))
def shape(e):
    q=(e[:,2:]!=0)&(e[:,2:]==e[:,1:-1])&(e[:,1:-1]==e[:,:-2])
    last=np.max(np.where(q,np.arange(2,24)[None,:],-1),axis=1)
    return np.column_stack((q.sum(1),np.where(last>=0,23-last,24)))
def make(e):
    z=np.roll(e.reshape(-1,2,12),5,axis=2).reshape(-1,24)
    assert np.array_equal(margins(e),margins(z))
    return shape(e),shape(z)
g0=np.column_stack((g0,margins(err)))
g1,g2=make(err)
test=np.zeros((1,24),int);test[0,8:11]=1
assert shape(test).tolist()==[[1,13]] and (make(test)[0]!=make(test)[1]).any()
a0=np.flatnonzero(ok)[0]
mut=hy.copy(); mut[ht>=t[a0]-tr.DAY]=~mut[ht>=t[a0]-tr.DAY]
assert np.array_equal(mut[i[a0]],hy[i[a0]])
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
mask=adj&(g1[:,0]>0)
pred["localized"]=np.where(mask,pred["real"],pred["margins"])
assert np.array_equal(pred["localized"][~mask],pred["margins"][~mask])
sw=(pred["real"]>p)!=(pred["margins"]>p)
cg=(pred["real"]>p)==y
summary={}
for name,sel in [('on',mask),('off',adj&~mask),('reverted',~adj)]:
    summary[name]={'n':int(sel.sum()),'switch':int((sw&sel).sum()),'repair':int((sw&sel&cg).sum()),'damage':int((sw&sel&~cg).sum())}
print(json.dumps(summary))
print("changed",int(np.any(g1[adj]!=g2[adj],axis=1).sum()),'closed',int((g1[adj,0]>0).sum()))
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,real_ci={k:np.quantile(boot["real"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="real"},local_ci={k:np.quantile(boot["localized"]-boot[k],[.025,.975]).tolist() for k in ("base","margins")})))
