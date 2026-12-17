import numpy as np,pandas as pd,hashlib,sys,json
from pathlib import Path
r=Path(sys.argv[1]); H=3600; cutoff=1640995200
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
p=r/'exotic115/private_predictions.npz'; assert sha(p)=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(p); assert (z['t']<cutoff).all()
A={}; B={}; hashes={}; rejected={}; F={}; expect={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def max_finite(p):
 v=p.tolist() if hasattr(p,'tolist') else list(p)
 n=len(v); parent=[-1]*n; maxlife=0.
 def root(i):
  while parent[i]!=i:
   parent[i]=parent[parent[i]];i=parent[i]
  return i
 for i in sorted(range(n),key=lambda j:(-v[j],j)):
  parent[i]=i
  for j in (i-1,i+1):
   if j<0 or j>=n or parent[j]<0:continue
   a,b=root(i),root(j)
   if a==b:continue
   if (v[a],-a)<(v[b],-b):a,b=b,a
   maxlife=max(maxlife,v[b]-v[i])
   parent[b]=a
 return maxlife
assert max_finite([0,2,1,3,0])==1
assert max_finite([0,1,2,3])==0
assert max_finite([3,1,3])==2
for year in (2020,2021):
 f=r/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'; hashes[year]=sha(f); assert hashes[year]==expect[year]
 a=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 ts=pd.to_datetime(a['datetime_utc'],utc=True).astype('int64').to_numpy()//10**9
 assert (ts%60==0).all() and (np.diff(ts)>0).all() and (ts<cutoff).all()
 p=a['open'].to_numpy(); c=a['close'].to_numpy()
 complete={}
 for i in np.flatnonzero(ts%H==0):
  if i+59>=len(ts) or ts[i+59]-ts[i]!=3540:continue
  pp=p[i:i+60];cc=c[i:i+60]
  if not np.all(np.isfinite(pp)) or not np.all(np.isfinite(cc)) or np.any(pp<=0) or np.any(cc<=0):continue
  complete[ts[i]+H]=(float(pp[0]),np.log(cc))
 for end,(op,path) in sorted(complete.items()):
  move=np.diff(np.r_[np.log(op),path])
  p=np.r_[np.log(op),path]
  diff=max_finite(p)-max_finite(-p)
  field=int(np.sign(diff)) if abs(diff)>1e-12 else 0
  side=int(np.sign(move.sum()));breadth=int(np.sign(np.sign(move).sum()))
  A[end]=(side,breadth,field)
  B[end]=(side,breadth,int(np.sign(np.argmax(p)-np.argmin(p))))
 rejected[year]=int(len(np.flatnonzero(ts%H==0))-len(complete))
o=z['t']-H;m=np.array([i in A and i-H in A for i in o])&(o>=1577836800)&(z['t']<cutoff)
o=o[m]; y=z['y'][m].astype(bool); p=z['cut'][m]>z['prior'][m];train=o<1609459200;test=~train
out=dict(train=int(train.sum()),monitor=int(test.sum()),invalid_hours=rejected,sha=hashes)
if min(train.sum(),test.sum())<6000:print(json.dumps(out|{'status':'coverage_below_protocol'}));sys.exit(0)
wt=np.where(y[train],1/y[train].sum(),1/(~y[train]).sum())
ot=o[test];yt=y[test];pt=p[test];half=ot<1625097600
def ba(p,y):return float((p[y].mean()+(~p[~y]).mean())/2)
def run(key):
 g={}
 for i,w in zip(np.flatnonzero(train),wt):
  k=(key(o[i]),bool(p[i]));n,no,yes=g.get(k,(0,0.,0.));g[k]=(n+1,no+w*(not y[i]),yes+w*y[i])
 q=pt.copy()
 for j,i in enumerate(np.flatnonzero(test)):
  n,no,yes=g.get((key(o[i]),bool(p[i])),(0,0.,0.))
  if n>=64 and ((p[i] and no>yes) or (not p[i] and yes>no)):q[j]=not p[i]
 return q
rng=np.random.default_rng(20261216);n=len(yt);groups=[]
for a in [half,~half]:
 dd=ot//604800;groups.append([np.flatnonzero(a&(dd==d)) for d in np.unique(dd[a])])
draws=[];rows=[]
for _ in range(1000):
 ix=np.concatenate([b[j] for b in groups for j in rng.integers(0,len(b),len(b))])
 if yt[ix].any() and (~yt[ix]).any():draws.append(ix)
 ix=((rng.integers(0,n,(n+167)//168)[:,None]+np.arange(168))%n).ravel()[:n]
 if yt[ix].any() and (~yt[ix]).any():rows.append(ix)
def summar(q):
 def ci(d):return np.quantile([ba(q[ix],yt[ix])-ba(pt[ix],yt[ix]) for ix in d],[.025,.975]).tolist()
 return dict(ba=ba(q,yt),delta=ba(q,yt)-ba(pt,yt),repairs=int(((q==yt)&(pt!=yt)).sum()),harms=int(((q!=yt)&(pt==yt)).sum()),calendar_ci=ci(draws),rows_ci=ci(rows),half=[ba(q[a],yt[a])-ba(pt[a],yt[a]) for a in [half,~half]])
out.update(ref=ba(pt,yt),primary=summar(run(lambda o:A[o])),none=summar(run(lambda o:A[o][:2])),extreme_order=summar(run(lambda o:B[o])),lag=summar(run(lambda o:A[o][:2]+A[o-H][2:])),missing_interhour=int((np.diff(ot)!=H).sum()),blocks=[len(x) for x in groups],start=int(ot.min()),end=int(ot.max()),reps=[len(draws),len(rows)])
print(json.dumps(out))
