import csv,gzip,json
from array import array
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import validate_minute_sources
H=3600; END=1640995200
root=Path('input')

p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
f=Path('exotic54/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(f) as a:ht,hp,hq=[a[k] for k in ('t','prior','cut')]
assert len(ht)==43800 and ht.max()<END
def gather(end,signal):
    want=end[:,None]-H*np.arange(23,-1,-1)
    i=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    assert (want[:,-1]==end).all()
    return signal[i],(ht[i]==want).all(1)

order=np.r_[np.arange(0,24,2),np.arange(1,24,2)]
def flat(w):return np.c_[w.mean(1),np.sqrt(np.mean(w*w,axis=1))]
def ordered(w):
    return np.c_[w[:,-6:].mean(1)-w[:,:6].mean(1),((w[:,1:]*w[:,:-1])>0).mean(1)]
demo=np.r_[np.ones(12),-np.ones(12)][None,:]
assert np.array_equal(flat(demo),flat(demo[:,order]))
assert not np.array_equal(ordered(demo),ordered(demo[:,order]))
end=t-D-H
s,ok=gather(end,hq-hp)
j=np.flatnonzero(ok)[0]
assert np.array_equal(s[j:j+1],gather(end[j:j+1],np.where(ht>end[j],999.,hq-hp))[0])
F=flat(s)
X=dict(flat=F,full=np.c_[F,ordered(s)], permuted=np.c_[F,ordered(s[:,order])])
MON=int(np.datetime64('2019','s').astype(int))
ev=t>=MON;train=(t<MON-20*D)&ok;matched=ev&ok
assert train.sum()>600 and matched.sum()>1000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
prob={'twin':baseline}
res=y[train]-q[train]
for label,W in X.items():
    u=W[train]; mu=u.mean(0); sd=np.maximum(1e-8,u.std(0)); u=(u-mu)/sd
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@res/len(u))
    zm=(W[matched]-mu)/sd
    def predict(z):
        w=baseline.copy()
        w[ok[ev]]=np.clip(w[ok[ev]]+.5*z@beta,0,1)
        return w
    prob[label]=predict(zm)
    if label=='full':
        zm[:,2:]=0
        prob['masked']=predict(zm)
pred={k:w>p[ev] for k,w in prob.items()}
_,g=np.unique((t[ev]-D).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),byclass=[{'correct':int(((delta==1)&(yy==k)).sum()),'harm':int(((delta==-1)&(yy==k)).sum())} for k in (0,1)],ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),brier=float(np.mean((prob[k]-yy)**2)),**contrast(d,base)) for k,d in pred.items()}

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,
    order_vs_summary=contrast(pred['full'],pred['flat']),order_vs_permuted=contrast(pred['full'],pred['permuted']),
    order_vs_masked=contrast(pred['full'],pred['masked'])),sort_keys=True))
