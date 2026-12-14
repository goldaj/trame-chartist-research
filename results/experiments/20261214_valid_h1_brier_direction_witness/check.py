import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
pins=['ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734','ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2','696e87a015c9a25db66b923bb04cde1627bd19896b536178088bfdc76f7c450e','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546']
files=[Path(a) for a in sys.argv[1:]]
assert len(files)==4
for f,h in zip(files,pins):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
def parse(f):
 r={}
 for l in f.read_text().splitlines():
  a=l.split(','); k=int(a[0]);assert k<1640995200 and k%3600==0 and k not in r
  r[k]=np.log(float(a[4])/float(a[1]))
 return r
e,b,n=map(parse,files[:3]);z=np.load(files[3]);t=z['t'];assert max(t)<1640995200
o=t-3600;y=z['y'].astype(bool);p=z['cut'];s=z['prior'];B=p>s
M=o.astype('datetime64[s]').astype('datetime64[M]')
off=logit(np.clip(p,1e-8,1-1e-8))
idx=[]; X=[]
for i,d in enumerate(o):
 k=list(range(d-25*3600,d-3600,3600))
 if any(j not in n or j-3600 not in n or j not in e or j not in b for j in k):continue
 rows=np.array([[n[j] for j in k],[e[j]-b[j] for j in k],[n[j-3600] for j in k]])
 X.append(np.c_[rows.sum(1),np.sign(rows).mean(1),rows[:,-6:].sum(1)]);idx.append(i)
I=np.array(idx);X=np.array(X)
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}
for name,lo,cut in [('long',1483228800,1577836800)]:
 tr=(t[I]<cut)&(o[I]>=lo); te=o[I]>=cut
 u={};q={}
 for j,k in enumerate(['native','synthetic','lag']):
  A=X[:,j]; Z=(A-A[tr].mean(0))/A[tr].std(0)
  V=Z[tr];Y=y[I][tr];P=off[I][tr]
  def loss(c):
   l=P+V@c
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),V.T@(expit(l)-Y)/len(Y)+.06*c
  f=minimize(loss,np.zeros(3),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
  u[k]=p.copy();u[k][I[te]]=expit(off[I][te]+Z[te]@f.x);q[k]=u[k]>s
 con=(q['native']==q['synthetic'])&(q['native']!=B);q['consensus']=np.where(con,q['native'],B)
 out[name]={'train':int(sum(tr))}
 for yr,a,b0 in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b0)
  w&=np.isin(np.arange(len(o)),I)
  d=np.flatnonzero(w); U=np.array([u[k] for k in ('native','synthetic','lag')]).T
  losses=np.square(p[d]-y[d])[:,None]-np.square(U[d]-y[d,None])
  accum=np.vstack([np.zeros((1,3)),losses.cumsum(axis=0)])
  out[name][yr]={'base':score(w,B,p)}
  out[name][yr].update({k:score(w,q[k],u[k]) for k in ('native','synthetic','lag')})
  for h in (168,672):
   left=np.searchsorted(o[d],o[d]-h*3600)
   right=np.searchsorted(t[d],o[d],side='left')
   val=accum[right]-accum[left];mx=val.max(axis=1)
   ok=(right-left>=72)&(mx>1e-12)&((np.abs(val-mx[:,None])<1e-12).sum(axis=1)==1)
   pick=val.argmax(axis=1); ii=np.flatnonzero(ok)
   f=p.copy();f[d[ii]]=U[d[ii],pick[ii]]; route=np.where(ok,pick,-1)
   qq=f>s; flip=(qq!=B)[d]; err=(B!=y)[d]; cal=(np.square(p-y)-np.square(f-y))[d]
   mar=np.abs(p-s)
   bins=np.searchsorted(np.quantile(mar[I[tr]],[.2,.4,.6,.8]),mar[d],side='right')
   groups=[]
   for mm in np.unique(M[d]):
    for bc in (0,1):
     for bn in range(5):
      mask=(M[d]==mm)&(B[d]==bc)&(bins==bn)
      groups.append((int(sum(err&mask)),int(sum(~err&mask)),int(sum(flip&mask))))
   rng=np.random.default_rng(42); sim=np.zeros(2048,dtype=int)
   for e0,n0,k in groups:
    if k:sim+=rng.hypergeometric(e0,n0,k,size=len(sim))
   out[name][yr][h]=score(w,qq,f)|{'flip_share':float(flip.mean()),'brier_gain_pp':100*float(cal.mean()),'gain_flip_pp':100*float(sum(cal[flip]))/len(cal),'gain_hold_pp':100*float(sum(cal[~flip]))/len(cal),'null_repairs':np.quantile(sim,[.05,.5,.95]).tolist()}

print(json.dumps(out))
