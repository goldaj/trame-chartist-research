import numpy as np,json,hashlib,sys,math
from pathlib import Path
wdir=Path(sys.argv[1]);f=Path(sys.argv[2])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
with np.load(f,allow_pickle=False) as g:t,y,p,cut=(g[k] for k in ('t','y','prior','cut'))
assert len(t)==43800 and np.all(t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970<2022) and sum(np.diff(t)!=3600)==1
A=np.loadtxt(wdir,delimiter=",",dtype=int);assert len(A)==17544 and np.all(np.diff(A[:,0])==3600)
t0=t-3600;k=(t0>=A[0,0])&(t0<=A[-1,0]);j=(t0[k]-A[0,0])//3600
assert np.array_equal(A[j,0],t0[k]); Y=y[k].astype(int);C=(cut[k]>p[k])==Y
years=(t0[k].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970);M=A[j,1:];metric={}
for name,scope in [('all',np.ones(len(Y),bool)),('2020',years==2020),('2021',years==2021)]:
 n=np.bincount(Y[scope],minlength=2);w=50/n;base=float(w@np.bincount(Y[scope&C],minlength=2));ss={}
 for key,v in zip(('any','short'),M.T):
  for d in (15,30,60):
   q=scope&(v>0)&(v<=d);r=np.bincount(Y[q&~C],minlength=2);cap=base+float(w@r)
   gap=60-base;need=0;ord=np.argsort(-w)
   if cap>=60:
    for c in ord:
     rr=min(int(r[c]),max(0,math.ceil((gap-1e-12)/w[c])));need+=rr;gap-=rr*w[c]
   else:need=None
   ss[f'{key}_{d}']=dict(covered=int(q.sum()),repairs=r.tolist(),oracle_pct=cap,min_repairs_for_60=need,wrong_covered_pct=float(100*np.mean(~C[q])) if q.any() else None,wrong_other_pct=float(100*np.mean(~C[scope&~q])))
 metric[name]=dict(n=int(scope.sum()),cut_ba_pct=base,by_branch=ss)
print(json.dumps(metric,indent=2))