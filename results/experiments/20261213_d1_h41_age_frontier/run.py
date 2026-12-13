import json
from hashlib import sha256
from pathlib import Path
import numpy as np
f=Path('daily39/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and (np.diff(t)==86400).all() and t.max()<int(np.datetime64('2022','s').astype(int))
assert (t%86400==0).all()
day=t//86400-1
years=day.astype('datetime64[D]').astype('datetime64[Y]').astype(int)+1970
wd=(day+3)%7 # 1970-01-01 was Thursday
b=q>p;y=y.astype(bool);err=b!=y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
base=w[~err].sum()
assert abs(base-.54521)<1e-5
out=dict(n=len(t),base=base,scopes={})
age=(wd-4)%7
for name,begin,end in [('all',2016,2021),('2020_21',2020,2021),('2020',2020,2020)]:
    sel=(years>=begin)&(years<=end)
    a=[]
    for days in range(1,8):
        mask=sel&(age<days);r=mask&err;g=w[r].sum()
        a.append(dict(days=days,origins=int(mask.sum()),errors=int(r.sum()),mass=float(g)))
    first={str(f):next((j['days'] for j in a if base+f*j['mass']>=.6),None) for f in (1,.75,.50)}
    ceilings={str(f):float(base+f*a[-1]['mass']) for f in (1,.75,.50)}
    out['scopes'][name]=dict(age=a,first=first,ceilings=ceilings)
print(json.dumps(out,indent=2))
