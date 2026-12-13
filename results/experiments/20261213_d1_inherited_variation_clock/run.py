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
    want=end[:,None]-np.arange(23,-1,-1)*H
    idx=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    return rr[idx],(ht[idx]==want).all(1)
def edge(a,threshold):
    ix=np.argmax(np.cumsum(abs(a),axis=1)>=threshold[:,None],axis=1)+1
    ok=(threshold>0)&(abs(a).sum(1)>=threshold)&(ix<24)
    return ix,ok
toy=np.zeros((2,24));toy[0,2]=1;toy[1,18]=1
assert edge(toy,np.ones(2)*.5)[0].tolist()==[3,19]
toy[0,20]=-4;assert edge(toy,np.ones(2)*.5)[0][0]==3
now=t-D-H
w,k=pull(now); old,l=pull(now-D); earlier,m=pull(now-2*D)
ix,hit=edge(w,abs(old).sum(1)/2); jx,lhit=edge(old,abs(earlier).sum(1)/2)
ok=k&l&m&hit&lhit
def mark(a,mid):
    cs=np.cumsum(a,axis=1);x=cs[np.arange(len(a)),mid-1]
    return (cs[:,-1]-x)/(24-mid)-x/mid
X=np.column_stack([mark(w,np.full(len(w),12)), mark(w,np.minimum(jx,23)),mark(w,np.minimum(ix,23))])
MON=int(np.datetime64('2019','s').astype(int))
ev=t>=MON;train=(t<MON-3*D)&ok;matched=ev&ok
assert train.sum()>100 and matched.sum()>100
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'twin':base}
res=y[train]-q[train]
for label,k in dict(fixed=0,delayed=1,intrinsic=2).items():
    sd=max(1e-8,X[train,k].std());z=X[train,k]/sd
    beta=np.mean(z*res)/(np.mean(z*z)+.1)
    w=baseline.copy(); w[ok[ev]]=np.clip(w[ok[ev]]+.5*X[matched,k]/sd*beta,0,1)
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
print(json.dumps(dict(prefix_sha=h.hexdigest(),train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,
    distinct=int((ix[matched]!=12).sum()),vsfixed=contrast(pred['intrinsic'],pred['fixed'])),sort_keys=True))

