import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
from scipy.stats import rankdata
files=[Path(a) for a in sys.argv[1:]]
assert len(files)==2
for f,h in zip(files,['ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
bank={}
for row in files[0].read_text().splitlines():
 t0,o,h,l,c,v,n=row.split(',')
 t0=int(t0); assert t0<1640995200 and t0%3600==0 and t0 not in bank
 o,h,l,c=np.log([float(a) for a in (o,h,l,c)])
 assert l<=min(o,c)<=max(o,c)<=h and float(v)>=0 and int(n)>0
 bank[t0]=(h,l,c)
z=np.load(files[1]);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-86400;assert np.all(o%86400==0);y=z['y'].astype(bool);p=z['additive'];s=z['prior'];B=p>s
M=o.astype('datetime64[s]').astype('datetime64[M]')
off=logit(np.clip(p,1e-8,1-1e-8))
idx=[]; X=[]
for i,d in enumerate(o):
 k=list(range(d-24*3600,d,3600))
 if any(j not in bank for j in k):continue
 X.append([bank[j] for j in k]);idx.append(i)
I=np.array(idx);X=np.array(X)
from sklearn.tree import DecisionTreeClassifier
H=X[:,:,0];L=X[:,:,1];C=X[:,-1,2]
width=H.max(1)-L.min(1)
pos=np.divide(C-L.min(1),width,out=np.full(len(C),.5),where=width>0)
hi=np.argmax(H,axis=1)/23.;lo=np.argmin(L,axis=1)/23.
# Interleave even and odd slots, preserving values and final price separately.
hiR=np.argmax(H[:,np.r_[np.arange(0,24,2),np.arange(1,24,2)]],axis=1)/23.;loR=np.argmin(L[:,np.r_[np.arange(0,24,2),np.arange(1,24,2)]],axis=1)/23.
F={'ordered':np.c_[pos,hi,lo],'interleaved':np.c_[pos,hiR,loR],'position':pos[:,None]}
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}
margin=float(np.quantile(abs(p-s)[(o>=1483228800)&(t<1577836800)],.2));out['margin_cutoff']=margin
for name,low,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[I]<cut)&(o[I]>=low);te=o[I]>=cut
 u={};q={}
 for label,V in F.items():
  clf=DecisionTreeClassifier(max_depth=2,min_samples_leaf=16,class_weight='balanced',random_state=42).fit(V[tr],y[I][tr])
  u[label]=p.copy();u[label][I[te]]=clf.predict_proba(V[te])[:,1]
  q[label]=B.copy();q[label][I[te]]=u[label][I[te]]>.5
 out[name]={'train':int(sum(tr))}
 for yr,start,end in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if start<cut:continue
  w=(o>=start)&(o<end)
  hh=w&(abs(p-s)>=margin)
  out[name][yr]={k:score(w,z,u.get(k))|{'large_margin_flips':int(sum(hh&(z!=B))),'large_margin_repairs':int(sum(hh&(z!=B)&(z==y))),'large_margin_harms':int(sum(hh&(z!=B)&(z!=y)))} for k,z in q.items()}
  out[name][yr]['base']=score(w,B,p)
print(json.dumps(out))
