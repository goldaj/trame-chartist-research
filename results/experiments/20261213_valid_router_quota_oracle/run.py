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
f=tw.encode(dt,x,i,vv)
m=when.astype('datetime64[s]').astype('datetime64[M]')

past=np.column_stack([x[i-j,-1]>x[i-j-1,-1] for j in (2,1,0)])
key=past.astype(int)@np.array([4,2,1])
pastamp=abs(np.log(x[i,-1]/x[i-1,-1]))
out=[]
for a in np.unique(m):
    b=int(a.astype('datetime64[s]').astype(int))
    tr=when<b-20*DAY;ev=m==a
    if tr.sum()<365:continue
    assert when[tr].max()+20*DAY<when[ev].min()
    q=y[tr].mean()
    num=np.bincount(key[tr],weights=y[tr],minlength=8)
    den=np.bincount(key[tr],minlength=8)
    w=(num[key[ev]]+32*q)/(den[key[ev]]+32)
    r=ridge(f['additive'][tr],f['additive'][ev],y[tr])
    out.append((when[ev],y[ev],r,w,np.full(ev.sum(),q),pastamp[ev]))
date,Y,r0,p,prior,amp=(np.concatenate(s) for s in zip(*out))
assert np.all(np.diff(date)==DAY) and date.max()<cut
o=datetime.fromisoformat('2017-01-01T00:00:00+00:00').timestamp()

late=date>=o
with np.load('daily39/private_predictions.npz') as z:
    assert sha256(Path('daily39/private_predictions.npz').read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    assert np.array_equal(date[late],z['t']) and np.array_equal(Y[late],z['y'])
r=r0[late]>prior[late]; w=p[late]>prior[late]; y=Y[late]
def ba(p):
    return float(100*np.mean([np.mean(p[y==k]==y[y==k]) for k in (0,1)]))
cap=r.copy(); upper=r.copy()
diagn={}
for b in (False,True):
    ix=np.flatnonzero((r!=w)&(r==b))
    good=w[ix]==y[ix]
    dp={0}
    greedy=0
    for j,k in enumerate(ix,1):
        if good[j-1] and greedy<j//4:
            greedy+=1
            cap[k]=w[k]
        if good[j-1]:
            dp |= {n+1 for n in dp if n+1<=j//4}
        assert greedy==max(dp)
    upper[ix[good]]=w[ix[good]]
    one=np.where(r==b,cap,r)
    diag=dict(disputes=len(ix),perfect_repair_no_cap=int(good.sum()),perfect_repair_prefix_cap=greedy,ba_only=ba(one))
    diagn[str(int(b))]=diag
print(json.dumps(dict(n=len(y),class_n=[int(np.sum(y==k)) for k in (0,1)],base=ba(r),
    quota_oracle=ba(cap),unlimited_oracle=ba(upper),orientations=diagn),sort_keys=True))
