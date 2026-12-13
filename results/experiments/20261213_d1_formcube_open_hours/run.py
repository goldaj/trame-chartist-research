import csv,gzip,json
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
H=3600; END=1640995200

p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
source=Path('input/BTCUSD_bitstamp_hourly_2012-2026.csv.gz')
h=sha256(); stamps=[]; returns=[]
with gzip.open(source,'rt',newline='') as f:
    assert next(f).strip()=='datetime_utc,open,high,low,close,volume'
    for line in f:
        ts=int(datetime.fromisoformat(line.split(',',1)[0]).timestamp())+H
        if ts>=END: break
        if ts<t.min()-4*D: continue
        _,o,_,_,c,_=next(csv.reader([line]))
        o,c=float(o),float(c)
        assert o>0 and c>0
        stamps.append(ts);returns.append(np.log(c/o)); h.update(line.encode())
assert h.hexdigest()=='9f98833077d6c321a5ecdc362c653d87cf267344e525958d52ca4c8d2a743b55'
ht=np.asarray(stamps); rr=np.asarray(returns)
assert (np.diff(ht)>0).all() and (ht%H==0).all() and ht.max()<END
def pull(end):
    want=end[:,None]-np.arange(20,-1,-1)*H
    idx=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    return rr[idx],(ht[idx]==want).all(1)
def canonical(x):
    fac=3**np.arange(x.shape[-1]-1,-1,-1)
    return np.minimum(x@fac,x[...,::-1]@fac)
def closed(x):
    c=canonical(x)
    h=np.stack([(x==0).sum(-1),(x==1).sum(-1)],-1)
    count_equal=(h==h[:,[0],:]).all(axis=(1,2))
    diverge=(c[:,0]!=c[:,1])&(c[:,0]!=c[:,2])&(c[:,1]!=c[:,2])
    return count_equal&diverge
allw=(np.arange(3**12,dtype=np.int32)[:,None]//(3**np.arange(11,-1,-1))%3).astype(np.int8)
closed9=closed(allw[:,:9].reshape(-1,3,3))
closed12=closed(allw.reshape(-1,3,4))
mass=(closed9|closed12).reshape(3**7,3**5).sum(1)
fac=3**np.arange(6,-1,-1)
assert mass[np.array([0,0,0,1,1,1,0])@fac]==0
assert mass[np.array([0,0,1,1,0,1,0])@fac]==2
def data(a):
    low=(a==0).sum(1); high=(a==2).sum(1)
    return np.c_[low,high,a[:,0],a[:,-1]]
prefix=np.column_stack([(np.arange(3**7)//v)%3 for v in fac])
def groups(a):
    return data(a)@np.array([8*9,9,3,1])
g=groups(prefix); marginal=np.bincount(g,weights=mass)/np.maximum(1,np.bincount(g))
def encode(w):
    a=w+1
    return np.c_[data(a),marginal[groups(a)]/243,mass[a@fac]/243]

now=t-D-H;w,ok=pull(now)
X=encode(np.sign(np.where(abs(w)>1e-12,w,0)).astype(int).reshape(-1,7)).reshape(len(w),3,6).mean(1)
i=np.flatnonzero(ok)[0]
before=pull(now[i:i+1])[0].copy()
saved=rr.copy();rr[ht>now[i]]=111
assert np.array_equal(before,pull(now[i:i+1])[0])
rr=saved
MON=int(np.datetime64('2019','s').astype(int))
ev=t>=MON;train=(t<MON-3*D)&ok;matched=ev&ok
assert train.sum()>100 and matched.sum()>100
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'twin':base}
res=y[train]-q[train]
for tag, ix in dict(composition=[0,1,2,3],control=[0,1,2,3,4],open_mass=[0,1,2,3,5]).items():
    tr=X[train][:,ix]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
    target=y[train]-q[train]
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(len(ix)),u.T@(target-target.mean())/len(u))
    score=baseline.copy(); score[ok[ev]]=np.clip(score[ok[ev]]+.5*((X[matched][:,ix]-mu)/sd)@beta,0,1)
    pred[tag]=score>p[ev]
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

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,
    viable=int((X[matched,5]>0).sum()),distinct=int((X[matched,5]!=X[matched,4]).sum()),
    marginal=contrast(pred['open_mass'],pred['control'])),sort_keys=True))

