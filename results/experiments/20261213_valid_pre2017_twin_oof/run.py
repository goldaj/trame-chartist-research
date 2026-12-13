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
cut=int(np.datetime64('2017-01-01','s').astype(int))
t=[]; v=[]; c=[]
with gzip.open(P,'rt',encoding='utf-8',newline='') as f:
    rows=csv.reader(f)
    assert next(rows)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rows:
        if row[0][:4]>='2017':break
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
out=[]; bands=[]
sh=sha256()
for a in np.unique(m):
    b=int(a.astype('datetime64[s]').astype(int))
    tr=when<b-20*DAY; ev=m==a
    if tr.sum()<365:continue
    assert when[tr].max()+20*DAY<when[ev].min()
    p=np.repeat(y[tr].mean(),ev.sum())
    r=ridge(f['additive'][tr],f['additive'][ev],y[tr])
    c=ridge(f['twin'][tr],f['twin'][ev],y[tr])
    aa=amp[ev]>np.median(amp[tr])
    out.append((when[ev],y[ev],r,c,p,aa))
    bands.append(str(a))
assert len(bands)==46
date,y,r,c,p,a=(np.concatenate(s) for s in zip(*out))
assert len(y)==1402 and date.max()<cut and np.all(np.diff(date)>0)
for k,z in zip(('t','y','repere','candidat','prior','amplitude'),(date,y,r,c,p,a)):
    sh.update(k.encode());sh.update(z.tobytes())
z0=r>p; z1=c>p; flip=z0!=z1
if __import__('sys').argv[1]!='-':
    np.savez_compressed(__import__('sys').argv[1],t=date,y=y,repere=r,candidat=c,prior=p,amplitude=a)
print(json.dumps(dict(folds=len(bands),first=bands[0],last=bands[-1],n=len(y),source_sha256=SOURCE,
    content_sha256=sh.hexdigest(),total_flips=int(flip.sum()),n_months_flip=int(np.unique(date[flip].astype('datetime64[s]').astype('datetime64[M]')).size),
    repairs_harms=[[int((flip&(y==k)&(z1==y)).sum()),int((flip&(y==k)&(z1!=y)).sum())] for k in (0,1)]),sort_keys=True))
