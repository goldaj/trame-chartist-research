from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
d=Path("exotic54/private_predictions.npz")
assert sha256(d.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
a=np.load(d); t, y, p, q=[a[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and np.all(np.diff(t)>0) and t.max()<tr.END
wanted=t[:,None]-np.arange(9,1,-1)[None,:]*tr.H1
i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
ok=(t[i]==wanted).all(1)
assert np.all(t[i[ok]]<t[ok,None]-tr.H1)
def shape(a):
    s=np.sign(np.cumsum(a,axis=1));last=np.zeros(len(a)); cnt=last.copy()
    at=np.full(len(a),-1);side=np.zeros(len(a))
    for j in range(a.shape[1]):
       x=s[:,j]; g=(x!=0)&(last!=0)&(x!=last)
       cnt+=g; at[g]=j;side[g]=x[g]
       last=np.where(x!=0,x,last)
    return np.column_stack((cnt,side,np.where(at<0,8,7-at)))
sample=np.array([[.4,.4,.4,-.9,-.9,.4,.4,.4]])
assert np.allclose(np.sort(sample),np.sort(np.roll(sample,3,axis=1)))
assert np.any(shape(sample)!=shape(np.roll(sample,3,axis=1)))
e=y[i]-q[i]; er=np.roll(e,3,axis=1)
assert np.array_equal(np.sort(e,axis=1),np.sort(er,axis=1))
marg=np.column_stack((e.mean(1),(e*e).mean(1),y[i].mean(1),(e>0).sum(1)))
u,v=shape(e),shape(er)
base_ok=np.flatnonzero(ok)[0]
ym=y.copy();ym[t>=t[base_ok]-tr.H1]=~ym[t>=t[base_ok]-tr.H1]
assert np.array_equal(y[i[base_ok]],ym[i[base_ok]])
pred={k:q.copy() for k in ("base","margins","real","matched")}
g={"margins":marg,"real":np.column_stack((marg,u)),"matched":np.column_stack((marg,v))}
month=tr.month(t);adj=np.zeros(len(t),bool)
for j in np.unique(month):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.H1
    train=ok&(t<cutoff);ev=ok&(month==j)
    if train.sum()<720 or not ev.any():continue
    adj|=ev
    for name,vv in g.items():pred[name][ev]=tr.fit(vv,q,y,train,ev)
    yp=y.copy();yp[ev]=~yp[ev]
    assert np.array_equal(pred["real"][ev],tr.fit(g["real"],q,yp,train,ev))
assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
months,inv=np.unique(month,return_inverse=True)
draw=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
out={};boot={}
base=(q>p)==y
for k,z in pred.items():
    c=tr.confusion(y,z,p); tab=np.array([c[inv==i].sum(0) for i in range(len(months))])
    boot[k]=tr.ba(tab[draw].sum(1)); good=(z>p)==y
    out[k]=dict(ba=float(tr.ba(c.sum(0))),brier=float(((z-y)**2).mean()),repair=int((good&~base).sum()),damage=int((~good&base).sum()))
print(json.dumps(dict(n=len(t),adjusted=int(adj.sum()),token_change=int(np.any(u[adj]!=v[adj],axis=1).sum()),closed=int((u[adj,0]>0).sum()),decisions_vs_margins=int(((pred['real']>p)!=(pred['margins']>p)).sum()),scores=out,real_ci={k:np.quantile(boot["real"]-v,[.025,.975]).tolist() for k,v in boot.items() if k!="real"})))
