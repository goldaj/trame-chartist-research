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
def stamp(d):return int(np.datetime64(d,'s').astype(int))
use=(i>0)&(dt[i]-dt[i-1]==DAY)&(when>=stamp('2013-01-01'))&(when<stamp('2017-01-01')-20*DAY)
i=i[use];when=when[use];y=y[use]
u=np.log(x[i+1,11]/x[i,-1])
v=np.log(x[i+1,-1]/x[i+1,11])
assert np.array_equal(u+v>1e-12,y)
assert np.all(when-DAY==dt[i])
state=x[i,-1]>x[i-1,-1]
result={}
for era,m in [('2013_14',when<stamp('2015-01-01')),('2015_16',when>=stamp('2015-01-01'))]:
    for k in (0,1):
        a,b=u[m&(state==k)],v[m&(state==k)]
        N=len(a);assert N>100
        actual=float(np.mean(a+b>1e-12))
        hits=np.sum(N-np.searchsorted(np.sort(b),1e-12-a,side='right'))
        witness=float(hits/N**2)
        assert np.isclose(witness,np.mean((a[:,None]+b[None,:])>1e-12))
        result[f'{era}_{k}']=dict(N=N,actual=actual,witness=witness,delta=actual-witness,correlation=float(np.corrcoef(a,b)[0,1]))
print(json.dumps(result,sort_keys=True))
