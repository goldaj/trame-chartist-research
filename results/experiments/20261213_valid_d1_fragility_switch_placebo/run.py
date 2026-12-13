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
def signs(x): return np.sign(np.where(abs(x)>1e-12,x,0))
def token(a):
    s=a.sum(1)
    signed=signs(s)
    top=a[np.arange(len(a)),abs(a).argmax(1)]
    f=(signs(s[:,None]-a)*signed[:,None]<0).mean(1)
    return np.c_[signed,signs(s-top),signed*f]
toy=np.zeros((2,24));toy[0,:3]=[3,-1,-1];toy[1,:3]=[.5,.5,0]
assert np.allclose(token(toy),[[1,-1,1/24],[1,1,0]])
now=t-D-H
w,ok=pull(now); X=token(w)
i=np.flatnonzero(ok)[0]
saved=rr.copy()
rr[ht>now[i]]=111
assert np.array_equal(token(pull(now[i:i+1])[0])[0],X[i])
rr=saved
MON=int(np.datetime64('2019','s').astype(int))
ev=t>=MON;train=(t<MON-3*D)&ok;matched=ev&ok
assert train.sum()>100 and matched.sum()>100
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'twin':base}
res=y[train]-q[train]
for label,k in dict(direction=0,trimmed=1,fragility=2).items():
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

active=(X[ev,2]!=0)&ok[ev]
sw=pred['fragility']!=base
assert not np.any(sw&~active) and sw.sum()==37 and active.sum()==456
cutoff=np.quantile(abs(q[train]-p[train]),[.2,.4,.6,.8])
vals=np.digitize(abs(q[ev]-p[ev]),cutoff)
yr=t[ev].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
yro=(t[ev]-D).astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
rng=np.random.default_rng(20261213)
gain=np.where(base==yy,-1,1)*np.where(yy,.5/yy.sum(),.5/(~yy).sum())
sim=np.zeros(5000); sizes=[]
for G in np.unique(yro*10+base.astype(int)*5+vals):
    pool=np.flatnonzero(active & (yro*10+base.astype(int)*5+vals==G))
    n=int(sw[pool].sum())
    if not n:continue
    for i in range(len(sim)):sim[i]+=gain[rng.choice(pool,n,replace=False)].sum()
    sizes.append((len(pool),n))
target=gain[sw].sum()
assert sum(n for _,n in sizes)==int(sw.sum())
print(json.dumps(dict(gain=float(target),q=np.quantile(sim,[.05,.5,.95]).tolist(),
    above=float(np.mean(sim>=target-1e-12)),strata=len(sizes),
    annual={int(j):[int((sw&(yr==j)&(base!=yy)).sum()),int((sw&(yr==j)&(base==yy)).sum())] for j in np.unique(yr)},
    cap=ba(base,yy)+gain[active&(base!=yy)].sum(),nn=len(yy)),sort_keys=True))

