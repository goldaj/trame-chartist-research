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
from numpy.lib.stride_tricks import sliding_window_view
def signed_cert(r, contiguous):
    total=r.sum(axis=1)
    sign=np.sign(total)
    s=r*sign[:,None]
    W=sliding_window_view(s,3,axis=1).sum(axis=2)
    adverse=W.max(axis=1) if contiguous else np.sort(s,axis=1)[:,-3:].sum(axis=1)
    cert=(abs(total)>adverse+1e-12)&(abs(total)>1e-12)
    if contiguous:
        checks=(abs(total)[:,None]-W>1e-12).all(axis=1)&(abs(total)>1e-12)
        assert np.array_equal(cert,checks)
    return np.c_[sign*cert,(abs(total)-adverse)/np.maximum(abs(r).sum(axis=1),1e-12)]
pair=np.array([[2,2,2,-.5,-.5,-.5],[2,-.5,2,-.5,2,-.5]])
assert list(signed_cert(pair,True)[:,0])==[0,1] and np.array_equal(*signed_cert(pair,False))
from itertools import combinations
r=np.array([[-2.,-3,1,1.3,-1],[1,-.4,1,-.5,1]])
total=r.sum(axis=1); sg=np.sign(total)
drops=np.column_stack([r[:,list(j)].sum(axis=1) for j in combinations(range(r.shape[1]),3)])
assert np.array_equal(signed_cert(r,False)[:,0]!=0,((total[:,None]-drops)*sg[:,None]>1e-12).all(axis=1))
def features(x,i):
    r=np.diff(np.log(np.column_stack([x[i-1,-1],x[i]])),axis=1)
    return signed_cert(r,True),signed_cert(r[:,(np.arange(24)*5)%24],True),signed_cert(r,False)
ct,hist,arb=features(x,i)
xf=x.copy();xf[i[-1]+1]*=17
assert all(np.array_equal(a,b) for a,b in zip((ct,hist,arb),features(xf,i)))
oa,ma=ct[:,0],hist[:,0]
orig,median=oa,ma
f=tw.encode(dt,x,i,vv)['additive']
X=dict(twin=f,contiguous=np.c_[f,ct],hist=np.c_[f,hist],arbitrary=np.c_[f,arb])
out=[]; refs=[]; ranks=[]
for year in range(2017,2022):
    a,b=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
    tr=when<a-20*DAY;ev=(when>=a)&(when<b)
    assert when[tr].max()+20*DAY<when[ev].min()
    out.append((when[ev],y[ev],np.full(ev.sum(),y[tr].mean()),orig[ev],median[ev]))
    refs.append({k:ridge(v[tr],v[ev],y[tr]) for k,v in X.items()})
t,y,s,oa,ma=map(np.concatenate,zip(*out))
pred={k:np.concatenate([a[k] for a in refs]) for k in X}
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
      brier=float(np.mean((v-y)**2)),flips=int(f.sum()),
      repairs_harms=[[int((f&(y==k)&(c==y)).sum()),int((f&(y==k)&(c!=y)).sum())] for k in (0,1)])
print(json.dumps(dict(n=len(y),nonzero_worst=int(np.count_nonzero(oa)),nonzero_median=int(np.count_nonzero(ma)),
    arms={k:stats(v) for k,v in pred.items()},comparison={k:paired(pred['contiguous'],pred[k]) for k in ('hist','arbitrary','twin')}, cert_difference=int(np.sum(oa!=ma)), cert_arbitrary=int(np.sum(arb[(when>=1483228800),0]!=0))),sort_keys=True))
