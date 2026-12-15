import sys,hashlib,io,contextlib,json
from pathlib import Path
import numpy as np
p=Path(sys.argv.pop(1));raw=p.read_bytes()
z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(raw.decode(),str(p),'exec'),z)
E=z['E'];T=z['T']
a=z['a'][E]>.5;b=z['b'][E]>.5;h=z['switch'][4][E]>.5
y=z['y'][E];d=a!=b
t=np.median(z['U'][T,3]);high=z['U'][E,3]>t
quarter=z['M'][E].astype(int)//3
sw=h!=a
assert np.all(~sw|d) and sum(sw)==187
C=[]
for m in np.unique(quarter):
    for k in (False,True):
        for v in (False,True):
            i=np.flatnonzero((quarter==m)&(a==k)&(high==v)&d)
            if len(i):C.append(i)
assert sum(map(len,C))==int(sum(d))
w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
base=a==y
def sc(s):
    v=(np.where(s,b,a)==y)
    return [float(w@v),int(sum(v&~base)),int(sum(~v&base))]
rng=np.random.default_rng(20261215)
R=[]
for _ in range(256):
    p=np.zeros(len(y),bool)
    for i in C:p[i]=np.roll(sw[i],rng.integers(len(i)));assert sum(sw[i])==sum(p[i])
    R.append(sc(p))
actual=sc(sw);assert np.isclose(actual[0],.5218164747739289,atol=1e-12,rtol=0)
baseBA=float(w@base)
oracle=np.sort(w[(b==y)&~base])[::-1]
A=np.array(R)
print(json.dumps(dict(route_sha256=hashlib.sha256(raw).hexdigest(),baseline=baseBA,actual=actual,
  cells=len(C),nontrivial=int(sum(0<sum(sw[i])<len(i) for i in C)),switches=int(sum(sw)),
  null_median=np.median(A,axis=0).tolist(),null_ba_90=np.quantile(A[:,0],[.05,.95]).tolist(),
  as_good=int(sum(A[:,0]>=actual[0]-1e-12)),oracle_free=baseBA+sum(oracle),
  oracle_at_budget=baseBA+sum(oracle[:sum(sw)]),available_repairs=len(oracle)),indent=2))
