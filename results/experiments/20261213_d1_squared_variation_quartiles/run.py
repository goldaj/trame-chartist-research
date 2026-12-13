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

assert np.all(dt[i]-dt[i-1]==DAY)

def encode(now,prev):
    r=np.diff(np.log(np.column_stack([prev, now])),axis=1)
    c=np.cumsum(r*r,axis=1)
    sq=c[:,-1]
    ends=np.zeros((len(r),5),dtype=int)
    ends[:,-1]=24
    for j in (1,2,3):
        at=np.sum(c<sq[:,None]*j/4,axis=1)+1
        ends[:,j]=np.where(sq>0,np.minimum(np.maximum(at,ends[:,j-1]+1),20+j),j*6)
    d=np.diff(ends,axis=1)
    rev=np.c_[np.zeros(len(r),int),np.cumsum(d[:,::-1],axis=1)]
    fx=np.broadcast_to(np.arange(5)*6,ends.shape)
    assert (d>0).all() and np.array_equal(np.sort(np.diff(rev,axis=1)),np.sort(d))
    a=np.maximum(abs(r).sum(axis=1),1e-12)
    z=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    def f(j):
        q=np.diff(z[np.arange(len(r))[:,None],j],axis=1)/a[:,None]
        assert np.allclose(q.sum(axis=1),z[:,-1]/a,atol=1e-15,rtol=0)
        return q
    return np.c_[z[:,-1]/a,np.divide(np.max(r*r,axis=1),sq,out=np.zeros_like(sq),where=sq>0)],f(ends),f(rev),f(fx),ends,rev
front=encode(x[i],x[i-1,-1])
xf=x.copy();xf[i[-1]+1]*=17
assert all(np.array_equal(a,b) for a,b in zip(front,encode(xf[i],xf[i-1,-1])))
assert np.array_equal(encode(np.ones((1,24)),np.ones(1))[-2],np.array([[0,6,12,18,24]]))
m,real,rev,fix,ee,ff=front
f=tw.encode(dt,x,i,vv)['additive']
X=dict(twin=f,margins=np.c_[f,m],real=np.c_[f,m,real],reverse=np.c_[f,m,rev],fixed=np.c_[f,m,fix])
out=[]; refs=[]; ranks=[]
for year in range(2017,2022):
    a,b=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
    tr=when<a-20*DAY;ev=(when>=a)&(when<b)
    assert when[tr].max()+20*DAY<when[ev].min()
    out.append((when[ev],y[ev],np.full(ev.sum(),y[tr].mean()),ee[ev],ff[ev]))
    refs.append({k:ridge(v[tr],v[ev],y[tr]) for k,v in X.items()})
t,y,s,oa,ma=map(np.concatenate,zip(*out))
pred={k:np.concatenate([a[k] for a in refs]) for k in X}
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as z:
    for a,b in [(t,z['t']),(y,z['y']),(s,z['prior']),(pred['twin'],z['additive'])]:
        assert np.array_equal(a,b)
_,g=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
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
      brier=float(np.mean((v-y)**2)),flips=int(f.sum()),
      repairs_harms=[[int((f&(y==k)&(c==y)).sum()),int((f&(y==k)&(c!=y)).sum())] for k in (0,1)])

print(json.dumps(dict(n=len(y),different_lengths=int(np.any(oa!=ma,axis=1).sum()),
  flip_real_reverse=int(np.sum((pred['real']>s)!=(pred['reverse']>s))),
  mean_lengths=np.diff(oa,axis=1).mean(axis=0).tolist(),
  arms={k:stats(v) for k,v in pred.items()},comparison={k:paired(pred['real'],pred[k]) for k in ('margins','reverse','fixed','twin')}),sort_keys=True))
