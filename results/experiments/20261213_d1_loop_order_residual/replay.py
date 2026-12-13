from pathlib import Path
from hashlib import sha256
from datetime import datetime
import csv,gzip,json
import numpy as np
from research.s3r_d1 import twin as tw
from research.s3r_d1.compass_d1 import daily,cohort,DAY
from research.s3r_exotic.orbit import ridge
from research.s3r_exotic.dr8 import files,SOURCE

P=files(Path('input'),'H1')[0]
assert sha256(P.read_bytes()).hexdigest()==SOURCE
cut=int(np.datetime64('2022-01-01','s').astype(int))
t=[]; v=[]; c=[]
with gzip.open(P,'rt',encoding='utf-8',newline='') as f:
    rows=csv.reader(f)
    assert next(rows)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rows:
        if row[0][:4]>='2022':break
        q=int(datetime.fromisoformat(row[0]).timestamp())
        assert row[0].endswith('+00:00') and q%3600==0 and (not t or t[-1]<q)
        t.append(q);c.append(float(row[4]));v.append(float(row[5]))
dt,x=daily(np.asarray(t),np.asarray(c)); vt,vv=daily(np.asarray(t),np.asarray(v))
assert np.array_equal(dt,vt) and np.all(x>0) and np.all(vv>=0)
i=cohort(dt); i=i[dt[i+1]<cut]
when=dt[i+1]
y=x[i+1,-1]>x[i,-1]
amp=abs(np.log(x[i+1,-1]/x[i,-1]))

assert np.all(i>=2) and np.all(dt[i]-dt[i-2]==2*DAY)
from itertools import product, pairwise
from collections import Counter
import json

C=((0,1),(1,2),(2,0))
def j(w):
    n=Counter(pairwise(w))
    currents=tuple(n[a,b]-n[b,a] for a,b in C)
    if w[0]==w[-1]:
        assert len(set(currents))==1
    return sum(currents)
def flags(w):
    return (j(w+(w[0],))!=0, w[-1]==w[0] and j(w)!=0,
            any(w[i]==w[-1] and j(w[i:])!=0 for i in range(len(w)-1)))
def first(w):
    out=[0,0,0]
    for i in range(2,len(w)+1):
        for k,b in enumerate(flags(w[:i])):
            if not out[k] and b: out[k]=i
    return tuple(out)

def key(w):
    return w[0],w[-1],*(w[1:-1].count(k) for k in range(3))
raw={}
num={}
sums={}
for w in product(range(3),repeat=8):
    n=first(w)[2]; z=np.asarray([bool(n),(n or 9)/9])
    k=key(w);raw[w]=z
    num[k]=num.get(k,0)+1
    sums[k]=sums.get(k,np.zeros(2))+z
for k in sums:
    sums[k]/=num[k]
assert len(sums)==252 and sum(num.values())==6561
def feature(x,i):
    a=np.diff(np.log(np.c_[x[i-1,-1],x[i]]),axis=1)[:,-8:]
    prev=np.diff(np.log(np.c_[x[i-2,-1],x[i-1]]),axis=1)
    tol=.25*np.median(abs(prev),axis=1)
    assert np.all(tol>=0)
    w=1+(a>tol[:,None]).astype(int)-(a<-tol[:,None]).astype(int)
    words=[tuple(row) for row in w]
    expected=np.stack([sums[key(u)] for u in words])
    actual=np.stack([raw[u] for u in words])
    simple=np.c_[np.sum(w==0,axis=1)/8,np.sum(w==2,axis=1)/8,w[:,0]/2,w[:,-1]/2]
    return np.c_[simple,expected],actual,actual-expected
common,act,res=feature(x,i)
xf=x.copy();xf[i[-1]+1]*=17
assert all(np.array_equal(a,b) for a,b in zip((common,act,res),feature(xf,i)))
f=tw.encode(dt,x,i,vv)['additive']
X=dict(twin=f,base=np.c_[f,common],full=np.c_[f,common,res])
out=[]; refs=[]
for year in range(2017,2022):
    a,b=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
    tr=when<a-20*DAY;ev=(when>=a)&(when<b)
    assert when[tr].max()+20*DAY<when[ev].min()
    out.append((when[ev],y[ev],np.full(ev.sum(),y[tr].mean()),act[ev,0].astype(bool)))
    arr={k:ridge(v[tr],v[ev],y[tr]) for k,v in X.items()}
    v=X['full']; mm=v[ev].copy(); mm[:,-2:]=v[tr,-2:].mean(axis=0)
    arr['masked']=ridge(v[tr],mm,y[tr])
    refs.append(arr)
t,y,s,closed=map(np.concatenate,zip(*out))
pred={k:np.concatenate([a[k] for a in refs]) for k in refs[0]}
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as z:
    for a,b in [(t,z['t']),(y,z['y']),(s,z['prior']),(pred['twin'],z['additive'])]:
        assert np.array_equal(a,b)
_,g=np.unique((t-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); inds=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=y==i)[inds].sum(axis=1) for i in (0,1)])
assert np.all(den)
z=pred['twin']>s
def paired(a,b):
    h=(a>s)==y; v=(b>s)==y
    delta=h.astype(int)-v
    x=np.array([np.bincount(g,weights=delta*(y==i))[inds].sum(axis=1) for i in (0,1)])
    return np.quantile(100*(x/den).mean(axis=0),[.025,.975]).tolist()
def stats(v):
    c=v>s
    f=c!=z
    return dict(ba=float(np.mean([np.mean((c[y==k]==y[y==k])) for k in (0,1)])*100),
      brier=float(np.mean((v-y)**2)),flips=int(f.sum()),open_flips=int((f&~closed).sum()),
      repairs_harms=[[int((f&(y==k)&(c==y)).sum()),int((f&(y==k)&(c!=y)).sum())] for k in (0,1)])

flip=(pred['full']>s)!=(pred['masked']>s)
print(json.dumps(dict(n=len(y),closed=int(closed.sum()),fixed_mask_flips=int(flip.sum()),fixed_mask_open=int((flip&~closed).sum()),
  arms={k:stats(v) for k,v in pred.items()},comparison={k:paired(pred['full'],pred[k]) for k in ('base','masked','twin')}),sort_keys=True))
