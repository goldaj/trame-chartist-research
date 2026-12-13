import json
from hashlib import sha256
from pathlib import Path
import numpy as np
H=3600; END=1640995200

p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
def encode(w):
    return w.mean(axis=1),np.cumprod(w[:,::-1],axis=1).sum(axis=1)/7
def pack(t,err,delay):
    j=np.arange(len(t)); ix=j[:,None]-(2+delay)-np.arange(6,-1,-1)
    ok=(ix>=0).all(axis=1)
    return encode(err[np.maximum(0,ix)]),ok
w=np.array([[0,1,1,1,0,0,0],[0,0,0,0,1,1,1]])
cnt,run=encode(w)
assert cnt[0]==cnt[1] and np.array_equal(run,[0,3/7])
demo=np.tile([0,1],10); changed=demo.copy();changed[9:]=1-demo[9:]
assert pack(np.arange(20)*D,demo,0)[0][1][10]==pack(np.arange(20)*D,changed,0)[0][1][10]
v=q>p; err=(v!=y)
(c,r),ok=pack(t,err,0);(_,l),delayed=pack(t,err,7)
ok&=delayed
X=np.column_stack([c,r,l])
MON=int(np.datetime64('2019','s').astype(int))
ev=t>=MON;train=(t<MON-3*D)&ok;matched=ev&ok
assert train.sum()>600 and matched.sum()==1096
yy=y[ev].astype(bool); base=v[ev]; baseline=q[ev]
pred={'twin':base}
res=y[train]-q[train]
sgn=2*v.astype(int)-1
for label,k in dict(count=0,run=1,delayed=2).items():
    mu=X[train,k].mean()
    sd=max(1e-8,X[train,k].std());z=(X[train,k]-mu)/sd*sgn[train]
    beta=np.mean(z*res)/(np.mean(z*z)+.1)
    w=baseline.copy(); w[ok[ev]]=np.clip(w[ok[ev]]+.5*(X[matched,k]-mu)/sd*sgn[matched]*beta,0,1)
    pred[label]=w>p[ev]
_,g=np.unique(t[ev].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),byclass=[{'correct':int(((delta==1)&(yy==k)).sum()),'harm':int(((delta==-1)&(yy==k)).sum())} for k in (0,1)],ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),**contrast(d,base)) for k,d in pred.items()}
print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,run_vs_count=contrast(pred['run'],pred['count'])),sort_keys=True))

