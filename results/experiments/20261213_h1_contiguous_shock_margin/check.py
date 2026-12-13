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
from numpy.lib.stride_tricks import sliding_window_view
def signed_cert(w):
    total=w.sum(axis=1)
    side=np.sign(total)
    s=w*side[:,None]
    worst=sliding_window_view(s,5,axis=1).sum(axis=2)
    mag=abs(total)
    margin=mag-worst.max(axis=1)
    signed=side*(margin>0)
    assert np.array_equal(signed,side*((mag[:,None]>worst).all(axis=1)))
    return np.c_[margin/np.maximum(np.abs(w).sum(axis=1),1),signed]
def encode(w):
    witness=signed_cert(w[:,(np.arange(60)*7)%60])
    return np.c_[w[:,:30].mean(1),w[:,30:].mean(1),(w==0).mean(1),signed_cert(w),witness]
toy=np.tile(np.r_[np.ones(5,dtype=int),-np.ones(3,dtype=int),np.zeros(52,dtype=int)],(1,1))
assert signed_cert(toy)[0,1]==0
assert signed_cert(np.roll(toy,2,axis=1))[0,1]==0
assert signed_cert(np.r_[1,0,0,0,0,1,0,0,0,0,1][None,:])[0,1]==1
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
for tag,cols in dict(static=[0,1,2],margin=[0,1,2,3],sign=[0,1,2,4],combined=[0,1,2,3,4],permuted=[0,1,2,5,6]).items():
    d=len(cols); tr=X[train][:,cols]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
    target=y[train]-q[train]
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(d),u.T@(target-target.mean())/len(u))
    score=baseline.copy(); score[ok[ev]]=np.clip(score[ok[ev]]+.5*((X[matched][:,cols]-mu)/sd)@beta,0,1)
    pred[tag]=score>p[ev]
_,g=np.unique((t[ev]-H).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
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
                      marginal=contrast(pred['combined'],pred['margin']), order=contrast(pred['combined'],pred['permuted']), cert_different=int((X[matched,4]!=X[matched,6]).sum())),sort_keys=True))
