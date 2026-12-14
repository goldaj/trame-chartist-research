import datetime as dt, hashlib, json,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
digest='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
with np.load(p,allow_pickle=False) as d:
    t=d['t'].astype('int64').ravel()
    y=d['y'].astype('int64').ravel()
    v=(d['cut']>d['prior']).ravel()
assert t.size==43800 and np.all(t%3600==0) and np.all(np.diff(t)>0)
year=np.array([dt.datetime.fromtimestamp(int(a),dt.timezone.utc).year for a in t])-2017
assert set(year)==set(range(5))
d=[dt.datetime.fromtimestamp(int(a)-3600,dt.timezone.utc) for a in t]
k=np.array([a.weekday()*24+a.hour for a in d])
m=12*k+np.array([a.month-1 for a in d])
f=5*m+np.array([(a.day-1)//7 for a in d])
w=.5/np.bincount(y)[y]*np.where(v==y,-1,1)
b=-w[w<0].sum()
def oracle(x, weights):
    K=x.max()+1
    z=x+K*year
    n=np.bincount(z,minlength=5*K).reshape(5,K)
    r=np.bincount(z,weights=weights,minlength=5*K).reshape(5,K)
    overall=r.sum(axis=0)
    good=(r>1e-14).all(axis=0)
    support=(n>=2).all(axis=0)
    cond=(overall>1e-14)
    masks=(cond,cond&support,good,good&support)
    assert np.all(~good|cond)
    return [{"cells":int(a.sum()),"oracle":float(b+overall[a].sum())} for a in masks]
parts=(k,m,f)
orig=[oracle(x,w) for x in parts]
groups=[np.flatnonzero((year==a)&(k==i)) for a in range(5) for i in np.unique(k)]
null=[]
for l in range(1,32):
    perm=w.copy()
    for g in groups:
        perm[g]=np.roll(w[g],l)
    null.append([[u['oracle'] for u in oracle(x,perm)] for x in parts])
print(json.dumps(dict(baseline=float(b),labels=["unconstrained","support","strict_all_years","strict_and_support"],partitions=["weekday_hour","plus_month","plus_week_in_month"],actual=orig,null_median=np.median(null,axis=0).tolist(),null_max=np.max(null,axis=0).tolist()),indent=2))
