import json
from hashlib import sha256
from pathlib import Path
import numpy as np
H=3600; END=1640995200
old=Path('tmp-h1-cut-pre2017/a.npz'); modern=Path('exotic54/private_predictions.npz')
def archive(path):
    with np.load(path) as a:return {n:a[n] for n in ('t','y','prior','cut')}
a=archive(old);b=archive(modern)
h=sha256()
for k,v in a.items():h.update(k.encode());h.update(v.tobytes())
assert h.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
assert sha256(modern.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
assert len(b['t'])==43800 and a['t'].max()<b['t'].min() and b['t'].max()<END
keys=list(a); t,y,p,q=[np.r_[a[k],b[k]] for k in keys]
assert keys==['t','y','prior','cut'] and set(y)=={False,True}
def residence(t,v):
    a=np.ones(len(t),dtype=int);prev=v.copy()
    for i in range(1,len(t)):
        if t[i]-t[i-1]==H:
            prev[i]=v[i-1]
            if v[i]==prev[i]:
                a[i]=min(24,a[i-1]+1)
    return a,prev
toy_t=np.arange(6)*H
toy=np.array([0,1,1,1,0,1],bool)
ages,_=residence(toy_t,toy)
assert ages.tolist()==[1,1,2,3,1,1]
changed=toy.copy();changed[4:]=True
assert np.array_equal(ages[:4],residence(toy_t,changed)[0][:4])
assert residence(toy_t[[1,2,4,5]],np.ones(4,bool))[0].tolist()==[1,2,1,2]
v=q>p;ages,prev=residence(t,v)
X=np.column_stack([abs(q-p),v,prev,ages/24,(2*v.astype(int)-1)*ages/24])
train=t<b['t'].min()-20*H
ev=np.arange(len(t))>=len(a['t'])
assert train.sum()>10000 and ev.sum()==43800
yy=y[ev].astype(bool); base=v[ev]; baseline=q[ev]
pred={'cut':base}
for tag,d in dict(margin_vote=3,age=4,signed_age=5).items():
    tr=X[train,:d]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
    target=y[train]-q[train]
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(d),u.T@(target-target.mean())/len(u))
    score=np.clip(baseline+.5*((X[ev,:d]-mu)/sd)@beta,0,1)
    pred[tag]=score>p[ev]
_,g=np.unique(t[ev].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())

res={k:dict(ba=ba(d,yy),**contrast(d,base)) for k,d in pred.items()}
print(json.dumps(dict(train=int(train.sum()),n=len(yy),res=res,
                      marginal=contrast(pred['signed_age'],pred['margin_vote'])),sort_keys=True))

