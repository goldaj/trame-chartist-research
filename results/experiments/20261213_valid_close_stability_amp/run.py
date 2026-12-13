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

def all_consistent(x,i,y):
    signs=x[i+1,-4:,None]>x[i,None,-4:]
    ok=(signs==y[:,None,None]).all(axis=(1,2))
    assert signs.shape==(len(i),4,4) and np.array_equal(signs[:,-1,-1],y)
    return ok
stable=all_consistent(x,i,y)
f=tw.encode(dt,x,i,vv)['additive']
quarter=when.astype('datetime64[s]').astype('datetime64[M]').astype(int)//3
base=[]; a=[]; b=[]; c=[]; evt=[]; st=[]; folds=[]
for year in range(2017,2022):
    beg,end=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
    tr=when<beg-20*DAY;ev=(when>=beg)&(when<end)
    assert when[tr].max()+20*DAY<when[ev].min()
    signal=tr&stable
    control=np.zeros(len(y),bool)
    for k in np.unique(quarter[tr]):
        for cls in (0,1):
            m=(quarter==k)&(y==cls)
            pool=np.flatnonzero(tr&m)
            n=int((signal&m).sum())
            if n:
                inds=((2*np.arange(n)+1)*len(pool))//(2*n)
                control[pool[inds]]=True
            assert np.sum(control&m)==n
    assert control.sum()==signal.sum()
    bins=np.searchsorted(np.quantile(amp[tr],[.25,.5,.75]),amp,side='right')
    m2=np.zeros(len(y),bool)
    for k in np.unique(quarter[tr]):
        for cls in (0,1):
            for bi in range(4):
                m=(quarter==k)&(y==cls)&(bins==bi)
                pool=np.flatnonzero(tr&m)
                n=int((signal&m).sum())
                if n:
                    inds=((2*np.arange(n)+1)*len(pool))//(2*n)
                    m2[pool[inds]]=True
                assert np.sum(m2&m)==n
    assert np.sum(m2)==np.sum(control)==np.sum(signal)
    c.append(ridge(f[m2],f[ev],y[m2]))
    base.append(ridge(f[tr],f[ev],y[tr]))
    a.append(ridge(f[signal],f[ev],y[signal]))
    b.append(ridge(f[control],f[ev],y[control]))
    st.append(np.full(ev.sum(),y[tr].mean()))
    evt.append(np.flatnonzero(ev))
    folds.append(dict(n=int(tr.sum()),stable=int(signal.sum()),overlap=int((m2&signal).sum()), amp=[float(amp[k].mean()) for k in [tr,signal,control,m2]],quartile_total=np.bincount(bins[tr],minlength=4).tolist(),quartile_stable=np.bincount(bins[signal],minlength=4).tolist()))
evt=np.concatenate(evt);q,pa,pb,pc,p=map(np.concatenate,(base,a,b,c,st))
t=when[evt];y=y[evt]
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as z:
    for u,v in [(t,z['t']),(y,z['y']),(p,z['prior']),(q,z['additive'])]:assert np.array_equal(u,v)
ref=q>p
def stat(z):
    d=z>p; flip=d!=ref
    return dict(ba=float((d[y].mean()+(~d[~y]).mean())/2),brier=float(np.mean((z-y)**2)),repair=int((flip&(d==y)).sum()),harm=int((flip&(d!=y)).sum()))
print(json.dumps(dict(n=len(y),folds=folds,base=stat(q),stable=stat(pa),matched=stat(pb), amplitude_matched=stat(pc)),sort_keys=True))
