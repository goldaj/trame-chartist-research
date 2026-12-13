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
for name,begin,end in [('all',2016,2021),('2020_21',2020,2021),('2020',2020,2020)]:
    sel=(years>=begin)&(years<=end)
    for k,m in [('friday',wd==4),('friday_saturday',(wd==4)|(wd==5))]:
        a=sel&m;r=a&err;g=w[r].sum()
        out['scopes'][f'{name}_{k}']=dict(coverage=int(a.sum()),errors=int(r.sum()),ceiling=base+g,
            required_fraction=(.6-base)/g if g else None)
print(json.dumps(out,indent=2))
