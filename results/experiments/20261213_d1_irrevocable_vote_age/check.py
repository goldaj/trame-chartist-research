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
def votes(x):
    return x[:,3::4,3]>x[:,::4,0]
def certify(v):
    yes=np.cumsum(v,axis=1)
    no=np.arange(1,7)-yes
    ready=(yes>=4)|(no>=3)
    assert np.all(ready[:,-1]) and np.all(ready[:,1:]>=ready[:,:-1])
    return yes[:,-1]>=4,np.argmax(ready,axis=1)+1
from itertools import product
for word in product((False,True),repeat=6):
    v=np.array([word])
    verdict,j=certify(v)
    assert verdict[0]==(sum(word)>=4)
    for k in range(1,7):
        a=sum(word[:k])
        assert (k>=j[0])==((a>=4) or (a+6-k<4))
v,ok2=gather(ht,h,end-7*tr.DAY)
ok&=ok2
sign,age=certify(votes(u))
_,lagage=certify(votes(v))
s=2*sign.astype(int)-1
def design(a):
    a=(7-a)/6
    return np.column_stack((s,a,s*a))
pred={k:q.copy() for k in ("base","verdict","age","lag")}
m=tr.month(t);adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff);ev=ok&(m==j)
    if train.sum()<90 or not ev.any():continue
    adj|=ev
    g={"verdict":s[:,None],"age":design(age),"lag":design(lagage)}
    for name,vv in g.items():pred[name][ev]=tr.fit(vv,q,y,train,ev)
    yp=y.copy();yp[ev]=~yp[ev]
    assert np.array_equal(pred["age"][ev],tr.fit(g["age"],q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
print("early",int((age[adj]<6).sum()),"age_changed",int((age[adj]!=lagage[adj]).sum()))
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,age_ci={k:np.quantile(boot["age"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="age"})))
