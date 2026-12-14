import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-3600;y=z['y'].astype(bool);p=z['cut'];s=z['prior'];B=p>s
M=o.astype('datetime64[s]').astype('datetime64[M]')
off=logit(np.clip(p,1e-8,1-1e-8))
def phase(t0):
 return (t0//3600)%24+24*(((t0//86400+3)%7)>=5)
def fit(ix,group,k):
 beta=np.zeros(k); count=sum(ix); P=off[ix]; g=group[ix];Y=y[ix]
 for _ in range(25):
  U=expit(P+beta[g])
  c=np.bincount(g,weights=(U-Y),minlength=k)/count+.06*beta
  h=np.bincount(g,weights=U*(1-U),minlength=k)/count+.06
  beta-=c/h
  if np.max(np.abs(c))<1e-11:break
 assert np.max(np.abs(c))<1e-9
 return beta
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}
g=phase(o)
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 w=(t<cut)&(o>=lo)
 beta=fit(w,g,48)
 v=fit(w,np.zeros(len(o),int),1)[0]
 probs={'phase':expit(off+beta[g]),'lag6':expit(off+beta[phase(o-21600)]),'constant':expit(off+v),'base':p}
 out[name]={'train':int(sum(w))}
 for yr,a,b0 in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b0)
  out[name][yr]={k:score(w,(u>s),u) for k,u in probs.items()}
print(json.dumps(out))
