import sys,csv,hashlib,json
from pathlib import Path
from datetime import date,datetime
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
a,pf=map(Path,sys.argv[1:])
for f,h in [(a,'2c9875c2c9b830dcef173bf3e16b966159b4f4c2c606e922df5bd01da9e4c090'),(pf,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')]:
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
R=list(csv.DictReader(a.open()));assert len(R)==175
day=lambda s:(date.fromisoformat(s)-date(1970,1,1)).days
A=np.array([int(datetime.fromisoformat(r['available_h1_utc']).timestamp())//3600 for r in R]);assert (np.diff(A)>0).all()
assert all(day(r['first_j1_origin_utc'])==day(r['available_h1_utc'][:10])+1 for r in R)
z=np.load(pf);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all()
o=t//3600-1;p=z['cut'];s=z['prior'];B=p>s;y=z['y'].astype(bool);l=logit(np.clip(p,1e-8,1-1e-8))
i=np.searchsorted(A,o,side='right')-1
assert np.all(A[i[i>=0]]<=o[i>=0])
age=o-A[i];ok=(i>=0)&(age<24)
M=o.astype('datetime64[h]').astype('datetime64[M]')
val=lambda k:np.array([float(r[k]) if r[k] else np.nan for r in R])
eq,mix,rev=map(val,['equal_age','mixed','revision'])
score=lambda q,m:100*np.mean([np.mean((q==y)[m&(y==c)]) for c in (0,1)])
te=o>=24*day('2021-01-01');out={'base':score(B,te),'n':int(sum(te))}
for nam,raw,valid in [('equal_age',eq[i],np.isfinite(eq[i])&np.isfinite(mix[i])),('mixed',mix[i],np.isfinite(eq[i])&np.isfinite(mix[i])),('age_equal',age,np.isfinite(eq[i])&np.isfinite(mix[i])),('revision',rev[i],np.isfinite(rev[i])),('age_revision',age,np.isfinite(rev[i]))]:
 support=ok&valid
 tr=support&(o>=24*day('2020-01-01'))&(t<1609459200)
 nn=np.bincount(i[tr],minlength=len(A));w=1/nn[i[tr]];w/=sum(w)
 v=raw[tr];mu=w@v;sd=np.sqrt(w@np.square(v-mu));assert sd>0
 X=(v-mu)/sd
 def loss(c):
  u=l[tr]+X*c[0]
  return float(w@(np.logaddexp(0,u)-u*y[tr])+.03*c@c),np.array([np.dot(w*X,expit(u)-y[tr])+.06*c[0]])
 f=minimize(loss,[0],method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-7
 pp=p.copy();j=support&te;pp[j]=expit(l[j]+(raw[j]-mu)/sd*f.x[0])
 q=pp>s;assert np.array_equal(q[~j],B[~j])
 change=q!=B;fix=te&change&(q==y);harm=te&change&(q!=y)
 Z=np.array([[sum(m&fix&(y==c))-sum(m&harm&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[te]) for m in [te&(M==k)]])
 boot=Z[np.random.default_rng(42).integers(0,len(Z),(4096,len(Z)))].sum(1);boot=boot[(boot[:,2:]>0).all(1)]
 out[nam]=dict(ba=score(q,te),train_ed=int(sum(nn>0)),test_ed=len(set(i[j])),support=int(sum(j)),repairs=int(sum(fix)),harms=int(sum(harm)),q05=float(np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),.05)),brier=float(np.square(pp[te]-y[te]).mean()))
print(json.dumps(out))
