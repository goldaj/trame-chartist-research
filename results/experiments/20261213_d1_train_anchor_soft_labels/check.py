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
def signs(t,ht,close):
    def get(x):
        j=np.minimum(np.searchsorted(ht,x),len(ht)-1)
        return close[j],ht[j]==x
    early,ok=get(t-tr.DAY)
    late,ok2=get(t)
    return (late>early).astype(float),ok&ok2
sign,match=signs(t,ht,h[:,3])
assert np.array_equal(sign[match],y[match])
cols=[]; oks=[]
for k in (-tr.H1,0,tr.H1):
    a,b=signs(t+k,ht,h[:,3]);cols.append(a);oks.append(b)
past_ok=ok.copy()
ok &=np.logical_and.reduce(oks)&(t+tr.H1<tr.END)
soft=np.mean(cols,axis=0)
ret=np.log(u[:,:,3]/u[:,:,0]).reshape(-1,4,6)
den=abs(ret).sum(2)
rat=np.divide(ret.sum(2),den,out=np.zeros_like(den),where=den>0)
f=np.column_stack((rat,(ret>0).mean(2)))
pred={k:q.copy() for k in ("base","hard","soft","placebo")}
m=tr.month(t);adj=np.zeros(len(t),bool);seen=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t+tr.H1<cutoff);ev=past_ok&(m==j)
    if train.sum()<90 or not ev.any():continue
    adj|=ev;seen|=train
    pseudo=soft.copy()
    for cl in (False,True):
        k=np.flatnonzero(train&(y==cl))
        pseudo[k]=np.roll(soft[k],17)
        assert np.array_equal(np.sort(soft[k]),np.sort(pseudo[k]))
    for name,v in {"hard":y,"soft":soft,"placebo":pseudo}.items():
        pred[name][ev]=tr.fit(f,q,v,train,ev)
    yp=soft.copy();yp[~train]=1-yp[~train]
    assert np.array_equal(pred["soft"][ev],tr.fit(f,q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
print("past_train_targets",int(seen.sum()),"soft_diff",int((seen&(soft!=y)).sum()))
months,inv=np.unique(m,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    v=tr.confusion(y,z,p); tab=np.array([v[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(v.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),scores=out,soft_ci={k:np.quantile(boot["soft"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="soft"})))
