import datetime as dt, json, hashlib, sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
digest='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
with np.load(p,allow_pickle=False) as d:
    t=d['t'].astype('int64').ravel()
    y=d['y'].astype('int64').ravel()
    pred=(d['additive']>d['prior']).ravel()
assert t.size==1826 and np.all(t%86400==0) and np.all(np.diff(t)==86400)
c=np.bincount(y,minlength=2)
d=[dt.datetime.fromtimestamp(int(a)-86400,dt.timezone.utc) for a in t]
assert max(a.year for a in d)<=2021
yr=np.array([a.year for a in d])
k=np.array([a.weekday() for a in d])
m=12*k+np.array([a.month-1 for a in d])
f=5*m+np.array([(a.day-1)//7 for a in d])
s=np.where(pred==y,-1,1)
base=np.array([(pred[y==i]==i).mean() for i in range(2)])
def bounds(x,cla,net):
    K=x.max()+1
    z=x+K*cla
    n=np.bincount(z,minlength=2*K).reshape(2,K)
    r=np.bincount(z,weights=net,minlength=2*K).reshape(2,K)/c[:,None]
    support=(n>=2).all(axis=0)
    good=r.sum(axis=0)>1e-14
    masks=(good,good&support,support&(r>1e-14).all(axis=0))
    return [{"cells":int(sum(use)), "gain_recall":r[:,use].sum(axis=1).tolist(),
             "oracle":float((base+r[:,use].sum(axis=1)).mean())} for use in masks]
parts=(k,m,f); actual=[bounds(x,y,s) for x in parts]
groups=[np.flatnonzero((yr==a)&(k==b)) for a in np.unique(yr) for b in np.unique(k)]
null=[]
for shift in range(1,32):
    perm=np.arange(t.size)
    for ids in groups:
        perm[ids]=np.roll(ids,shift)
    assert np.array_equal(k[perm],k) and np.array_equal(yr[perm],yr)
    null.append([[u['oracle'] for u in bounds(x,y[perm],s[perm])] for x in parts])
assert all(z[2]['oracle']<=z[1]['oracle']+1e-12 and z[1]['oracle']<=z[0]['oracle']+1e-12 for z in actual)
print(json.dumps(dict(baseline=float(base.mean()),baseline_recall=base.tolist(),partitions=["weekday","plus_month","plus_week_in_month"],
   labels=["unconstrained","support","strict_each_class"],actual=actual,
   null_median=np.median(null,axis=0).tolist(),null_max=np.max(null,axis=0).tolist()),indent=2))
