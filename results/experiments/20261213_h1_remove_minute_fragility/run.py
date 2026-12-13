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
ts=array('q'); ss=array('d')
for year in range(2013,2022):
    with gzip.open(root/f'BTCUSD_bitstamp_1min_{year}.csv.gz','rt') as f:
        rd=csv.reader(f);assert next(rd)[:6]==['datetime_utc','open','high','low','close','volume']
        for row in rd:
            z=int(datetime.fromisoformat(row[0]).timestamp())+60
            if z>=END:break
            assert row[0].endswith('+00:00') and z%60==0 and (not ts or z>ts[-1])
            o,c,v=float(row[1]),float(row[4]),float(row[5])
            assert min(o,c)>0 and v>=0
            ts.append(z);ss.append(np.log(c/o))
ts=np.asarray(ts);ss=np.asarray(ss)
def signs(x): return np.sign(np.where(abs(x)>1e-12,x,0))
def encode(a):
    s=a.sum(1); signed=signs(s)
    top=a[np.arange(len(a)),abs(a).argmax(1)]
    f=(signs(s[:,None]-a)*signed[:,None]<0).mean(1)
    return np.c_[signed,signs(s-top),signed*f]
toy=np.zeros((2,60));toy[0,:3]=[3,-1,-1];toy[1,:3]=[.5,.5,0]
assert np.allclose(encode(toy),[[1,-1,1/60],[1,1,0]])
def pull(time,s,end):
    want=end[:,None]-np.arange(59,-1,-1)*60
    j=np.minimum(np.searchsorted(time,want),len(time)-1)
    return s[j],(time[j]==want).all(1)
toy_t=np.arange(1,63)*60;toy_s=np.ones(62,dtype=int)
v,ok=pull(toy_t,toy_s,np.array([3600]));assert ok[0]
v2,ok2=pull(np.delete(toy_t,2),np.delete(toy_s,2),np.array([3600]));assert not ok2[0]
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
for label,k in dict(direction=0,trimmed=1,fragility=2).items():
    sd=max(1e-8,X[train,k].std()); z=X[train,k]/sd
    beta=np.mean(z*(y[train]-q[train]))/(np.mean(z*z)+.1)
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
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),**contrast(d,base)) for k,d in pred.items()}

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,
    fragile=int((X[matched,2]!=0).sum()),vsdirection=contrast(pred['fragility'],pred['direction'])),sort_keys=True))

