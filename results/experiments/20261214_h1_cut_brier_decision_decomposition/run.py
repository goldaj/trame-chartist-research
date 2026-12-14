import datetime as dt, json, hashlib, sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
with np.load(p,allow_pickle=False) as d:
    v={k:d[k].ravel() for k in ('t','y','prior','cut','fixed','hashed')}
t=v['t'].astype('int64'); y=v['y'].astype(bool); p=v['cut']
assert len(t)==43800 and np.all(t%3600==0) and np.all(np.diff(t)>0)
for k in ('cut','fixed','hashed','prior'):
    assert np.all((v[k]>=0)&(v[k]<=1))
years=np.array([dt.datetime.fromtimestamp(int(a),dt.timezone.utc).year for a in t])
assert set(years)==set(range(2017,2022))
keys=list(zip(years.tolist(),((t+3*86400)//604800).tolist()))
_,i=np.unique(keys,axis=0,return_inverse=True)
B=i.max()+1
block_n=np.bincount(i,minlength=B)
block_year=np.empty(B,dtype=int); block_year[i]=years
R=4096
rng=np.random.default_rng(20261214)
ix=np.concatenate([rng.choice(ids,(R,len(ids))) for a in range(2017,2022) if len(ids:=np.flatnonzero(block_year==a))],axis=1)
dn=block_n[ix].sum(axis=1)
def ba(q): return float((q[y].mean()+(~q[~y]).mean())/2)
def stat(q):
    h=(p>v['prior']); j=(q>v['prior']); ch=h!=j
    z=(q-y)**2-(p-y)**2
    parts=(z,np.where(ch,z,0),np.where(~ch,z,0))
    assert np.allclose(parts[0],parts[1]+parts[2])
    return dict(cut_ba=ba(h),control_ba=ba(j),changed=int(ch.sum()),repairs=int((ch&(h==y)).sum()),
        harms=int((ch&(j==y)).sum()),cut_brier=float(((p-y)**2).mean()),control_brier=float(((q-y)**2).mean()),
        brier_gain=[float(u.mean()) for u in parts],
        ci95=[np.quantile(np.bincount(i,weights=u,minlength=B)[ix].sum(axis=1)/dn,[.025,.975]).tolist() for u in parts],
        by_year={str(a):[float(u[years==a].mean()) for u in parts] for a in range(2017,2022)})
print(json.dumps({"blocks":int(B),**{k:stat(v[k]) for k in ("fixed","hashed")}},indent=2))
