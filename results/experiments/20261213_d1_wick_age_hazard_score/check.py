from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import state,gather,glyph
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
Q=[0.09595424986241416,0.060394661873234785,0.0027390011223305446]
def cuts(b,w,thr):
    hit=-(b*w)[:,5:8]>thr
    return np.where(hit.any(1),6+hit.argmax(1),9)
x=Path("daily39/private_predictions.npz"); assert sha256(x.read_bytes()).hexdigest()==REF
d=np.load(x); t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
end=t-tr.DAY-tr.H1
u,ok=gather(ht,h,end);v,ok2=gather(ht,h,end-7*tr.DAY)
ok&=ok2
b,w,s=state(u); bb,ww,_=state(v)
a=cuts(b,w,Q); l=cuts(bb,ww,Q); f=cuts(b,w,[Q[0]]*3)
g={"age":glyph(b,w,s,a),"constant_threshold":glyph(b,w,s,f),"fixed_clock":glyph(b,w,s,np.full(len(t),7)),"week_lag":glyph(b,w,s,l),"duration":a[:,None]/24}
pred={k:q.copy() for k in ("base",*g)}
m=tr.month(t); adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff); ev=ok&(m==j)
    if train.sum()<90 or not ev.any(): continue
    adj|=ev
    for name,z in g.items():
        pred[name][ev]=tr.fit(z,q,y,train,ev)
    yp=y.copy();yp[ev]=~yp[ev]
    assert np.array_equal(pred["age"][ev],tr.fit(g["age"],q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,age_ci={k:np.quantile(boot["age"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="age"})))
