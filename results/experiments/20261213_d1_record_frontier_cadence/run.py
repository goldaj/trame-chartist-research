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

def enc(now,prev):
    x=np.log(now)-np.log(prev[:,None])
    x=np.c_[np.zeros(len(x)),x]
    a=np.maximum(abs(np.diff(x,axis=1)).sum(axis=1),1e-12)
    ways=[]
    for i,w in enumerate(x):
        hi=lo=0.;last=0;s=[];d=[]
        for j,h in enumerate(w[1:],1):
            if h>hi or h<lo:
                d.append(j-last);s.append(1 if h>hi else -1)
                hi=max(hi,h);lo=min(lo,h);last=j
        ds=np.asarray(d);ss=np.array(s)
        inv=np.r_[False,ss[1:]!=ss[:-1]] if len(ds) else np.array([],bool)
        def run(z):
            total=max(float(z.sum()),1.)
            return [z[ss>0].sum()/total,z[ss<0].sum()/total,z[inv].sum()/total]
        assert np.array_equal(np.sort(ds),np.sort(ds[::-1]))
        ways.append(([len(ds)/24,inv.sum()/max(len(ds),1),float(np.mean(ss)) if len(ds) else 0.,last/24,
           lo/a[i],hi/a[i],w[-1]/a[i]],run(ds),run(ds[::-1]),run(np.ones(len(ds))),len(ds),last))
    return tuple(np.asarray(z) for z in zip(*ways))
f0=enc(np.exp(np.array([[0,0,1,-1,2]],float)),np.ones(1))
assert f0[4][0]==3 and f0[5][0]==5 and not np.array_equal(f0[1],f0[2])
F0=enc(x[i],x[i-1,-1])
xf=x.copy();xf[i[-1]+1]*=17
assert all(np.array_equal(a,b) for a,b in zip(F0,enc(xf[i],xf[i-1,-1])))
m,real,rev,iso,nrec,nlast=F0
f=tw.encode(dt,x,i,vv)['additive']
X=dict(twin=f,margins=np.c_[f,m],real=np.c_[f,m,real],reverse=np.c_[f,m,rev],equal=np.c_[f,m,iso])
out=[]; refs=[]; ranks=[]
for year in range(2017,2022):
    a,b=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
    tr=when<a-20*DAY;ev=(when>=a)&(when<b)
    assert when[tr].max()+20*DAY<when[ev].min()
    out.append((when[ev],y[ev],np.full(ev.sum(),y[tr].mean()),nrec[ev],np.any(real[ev]!=rev[ev],axis=1)))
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

print(json.dumps(dict(n=len(y),different=int(ma.sum()),mean_records=float(oa.mean()),
  flip_real_reverse=int(np.sum((pred['real']>s)!=(pred['reverse']>s))),
  arms={k:stats(v) for k,v in pred.items()},comparison={k:paired(pred['real'],pred[k]) for k in ('margins','reverse','equal','twin')}),sort_keys=True))
