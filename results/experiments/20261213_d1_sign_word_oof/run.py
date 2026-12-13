from pathlib import Path
from hashlib import sha256
from datetime import datetime
import csv,gzip,json
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY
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
base_close=x[:,-1]
past=np.column_stack([base_close[i-j]>base_close[i-j-1] for j in (2,1,0)])
assert np.array_equal(past[:,2],base_close[i]>base_close[i-1])
key=past.astype(int)@np.array([4,2,1])
k2=past.sum(1)
def match(table,tr,ev):
    q=y[tr].mean()
    num=np.bincount(table[tr],weights=y[tr],minlength=8)
    den=np.bincount(table[tr],minlength=8)
    return (num[table[ev]]+32*q)/(den[table[ev]]+32)
m=when.astype('datetime64[s]').astype('datetime64[M]')
out=[]
for a in np.unique(m):
    b=int(a.astype('datetime64[s]').astype(int))
    tr=when<b-20*DAY;ev=m==a
    if tr.sum()<365:continue
    assert when[tr].max()+20*DAY<when[ev].min()
    out.append((when[ev],y[ev],match(key,tr,ev),match(k2,tr,ev),np.full(ev.sum(),y[tr].mean())))
date,Y,p,pb,prior=(np.concatenate(s) for s in zip(*out))
assert len(date)==1402 and len(out)==46 and max(date)<cut
with np.load('tmp-valid-pre2017-oof/a.npz') as z:
    proof=sha256()
    for k in ('t','y','repere','candidat','prior','amplitude'):
        proof.update(k.encode());proof.update(z[k].tobytes())
    assert proof.hexdigest()=='b13942a3d2134c1e3d1fa0dfc6bb7e2d84eded94b8c9d9f985b0160dceb016fe'
    assert np.array_equal(date,z['t']) and np.array_equal(Y,z['y']) and np.array_equal(prior,z['prior'])
    base=z['repere']>prior; prev=z['candidat']>prior
def stats(v):
    c=v>prior
    f=c!=base
    rep=f&(c==Y)
    old=(prev!=base)&(prev==Y)
    return dict(flips=int(f.sum()),months=int(np.unique(date[f].astype('datetime64[s]').astype('datetime64[M]')).size),
      repairs_harms=[[int((f&(Y==k)&(c==Y)).sum()),int((f&(Y==k)&(c!=Y)).sum())] for k in (0,1)],
      exclusive_repairs=int((rep&~old).sum()),joint_repairs=int((rep&old).sum()))
print(json.dumps(dict(n=len(date),folds=len(out),word=stats(p),bag=stats(pb),
    word_bag_diff=int(np.sum((p>prior)!=(pb>prior)))),sort_keys=True))
