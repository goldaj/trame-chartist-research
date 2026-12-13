import csv,gzip,json
from array import array
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import validate_minute_sources
H=3600; END=1640995200
root=Path('input')
pins=validate_minute_sources(root,Path('input-manifest.json'))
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
ts=array('q'); ss=array('b')
for year in range(2013,2022):
    with gzip.open(root/f'BTCUSD_bitstamp_1min_{year}.csv.gz','rt') as f:
        rd=csv.reader(f);assert next(rd)[:6]==['datetime_utc','open','high','low','close','volume']
        for row in rd:
            z=int(datetime.fromisoformat(row[0]).timestamp())+60
            if z>=END:break
            assert row[0].endswith('+00:00') and z%60==0 and (not ts or z>ts[-1])
            o,c,v=float(row[1]),float(row[4]),float(row[5])
            assert min(o,c)>0 and v>=0
            ts.append(z);ss.append(((c>o)-(c<o)) if v else 0)
ts=np.asarray(ts);ss=np.asarray(ss)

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
def pull(time,s,end):
    want=end[:,None]-np.arange(6,-1,-1)*60
    j=np.minimum(np.searchsorted(time,want),len(time)-1)
    return s[j],(time[j]==want).all(1)
toy_t=np.arange(1,63)*60;toy_s=np.ones(62,dtype=int)
v,ok=pull(toy_t,toy_s,np.array([3600]));assert ok[0]
v2,ok2=pull(np.delete(toy_t,55),np.delete(toy_s,55),np.array([3600]));assert not ok2[0]
toy_s[-2:]=-1
assert np.array_equal(v,pull(toy_t,toy_s,np.array([3600]))[0])
out=[];masks=[]
for ids in np.array_split(np.arange(len(t)),max(1,len(t)//2048)):
    w,valid=pull(ts,ss,t[ids]-H-300);out.append(encode(w));masks.append(valid)
X=np.concatenate(out);ok=np.concatenate(masks)
train=(t<b['t'].min()-20*H)&ok; ev=np.arange(len(t))>=len(a['t']); matched=ev&ok
assert train.sum()>10000 and matched.sum()>30000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'cut':base}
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
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),**contrast(d,base)) for k,d in pred.items()}

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,
    viable=int((X[matched,5]>0).sum()),distinct=int((X[matched,5]!=X[matched,4]).sum()),
    marginal=contrast(pred['open_mass'],pred['control'])),sort_keys=True))

