from pathlib import Path
from hashlib import sha256
import json
import numpy as np
pa=Path('tmp-h1-cut-pre2017/a.npz')
pb=Path('exotic719/a/private_predictions.npz')
assert sha256(pb.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(pa) as a, np.load(pb) as b:
    h=sha256()
    for k in ('t','y','prior','cut'):
        h.update(k.encode());h.update(a[k].tobytes())
    assert h.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    t,u,v=np.intersect1d(a['t'],b['t_train'],return_indices=True)
    assert len(t)==25391 and t.max()<int(np.datetime64('2017','s').astype(int))
    assert np.array_equal(a['y'][u],b['y_train'][v])
    p0=a['prior'][u];p1=b['prior_train'][v]
    c=a['cut'][u]>p0

    r=b['ranks'][v]>p1
    Y=a['y'][u]
    conf=abs(a['cut'][u]-p0)
H=3600
limit=int(np.datetime64('2016','s').astype(int))
early=t<limit-20*H; late=t>=limit
def contexts(c,r):
    d=c!=r
    ii=np.arange(len(t)); j=np.maximum(0,ii[:,None]-np.arange(1,4))
    valid=(ii>=3)&np.all(t[j]==t[:,None]-H*np.arange(1,4),axis=1)
    pers=np.any(d[j]&(c[j]==c[:,None]),axis=1)&valid
    return d&valid,pers
d,per=contexts(c,r)
for k in np.flatnonzero(late)[::731]:
    rr=r.copy();cc=c.copy()
    rr[k+1:]=~rr[k+1:];cc[k+1:]=~cc[k+1:]
    dw,pw=contexts(cc,rr)
    assert np.array_equal(dw[:k+1],d[:k+1]) and np.array_equal(pw[:k+1],per[:k+1])
def gate(kind, labels):
    allow=np.zeros(len(t),bool); ledger=[]
    for b in (False,True):
        orient=d&(c==b)
        x=per if kind=='persistence' else (conf>np.median(conf[early&orient])) if kind=='confidence' else np.zeros(len(t),bool)
        q=np.mean(labels[early]!=b)
        for v in range(1 if kind=='orientation' else 2):
            cell=orient&(x==v)
            fit=cell&early
            n=fit.sum()
            right=np.sum(fit&(labels!=c))
            accept=n>=30 and right/n>q
            if accept:allow|=cell
            ledger.append((int(b),v,int(n),int(right),float(q),bool(accept)))
    return allow,ledger
flip=Y.copy(); flip[~early]=~flip[~early]
out={'cut':c[late]}; ledger={}
for kind in ('persistence','confidence','orientation'):
    allow,ledger[kind]=gate(kind,Y)
    assert np.array_equal(allow,gate(kind,flip)[0])
    count=[0,0];spent=[0,0];s=c.copy()
    for k in np.flatnonzero(late&d):
        j=int(c[k]);count[j]+=1
        if allow[k] and spent[j]<count[j]//4:
            s[k]=r[k];spent[j]+=1
        assert spent[j]<=count[j]//4
    out[kind]=s[late]
yy=Y[late]; c0=c[late]
_,g=np.unique(t[late].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rnd=np.random.default_rng(20261213)
inds=rnd.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==i)[inds].sum(axis=1) for i in (0,1)])
assert np.all(den)
def paired(a,b):
    delta=(a==yy).astype(int)-(b==yy).astype(int)
    a=np.array([np.bincount(g,weights=delta*(yy==i))[inds].sum(axis=1) for i in (0,1)])
    return np.quantile(100*(a/den).mean(0),[.025,.975]).tolist()
def score(z):
    f=z!=c0
    return dict(ba=100*np.mean([np.mean(z[yy==k]==yy[yy==k]) for k in (0,1)]),flips=int(f.sum()),
        net=[[int((f&(yy==k)&(z==yy)).sum()),int((f&(yy==k)&(z!=yy)).sum())] for k in (0,1)])
print(json.dumps(dict(train=int(early.sum()),eval=int(late.sum()),disputes=int((d&late).sum()),
  ledger=ledger,arms={k:score(v) for k,v in out.items()},
  ci={k:paired(out['persistence'],v) for k,v in out.items() if k!='persistence'}),sort_keys=True))
