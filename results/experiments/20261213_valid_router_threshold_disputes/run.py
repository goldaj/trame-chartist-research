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
    assert np.array_equal(date[late],z['t'])
    annual=z['prior']
m=prior[late]; r=r0[late]; w=p[late]
assert len(m)==1826
rm=r>m; ra=r>annual; wm=w>m; wa=w>annual
dm=rm!=wm; da=ra!=wa
out=dict(n=len(m),base_flip=int(np.sum(rm!=ra)),word_flip=int(np.sum(wm!=wa)),
  both_decisions_flip=int(np.sum((rm!=ra)&(wm!=wa))), monthly_disputes=int(dm.sum()),
  annual_disputes=int(da.sum()), monthly_only=int(np.sum(dm&~da)), annual_only=int(np.sum(~dm&da)),
  common=int(np.sum(dm&da)), common_direction_changed=int(np.sum(dm&da&(rm!=ra))))
assert out['monthly_disputes']==out['common']+out['monthly_only']
assert out['annual_disputes']==out['common']+out['annual_only']
print(json.dumps(out,sort_keys=True))
