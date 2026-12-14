import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
shas=['432471ba212041fedae0edeceffc18b71eb3cdfd60b2a75a59dd92a2de2e3b60','73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0','e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3','c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]==shas
def features(x,v):
 i,j=np.triu_indices(12,k=1)
 def concord(a,b):return (np.sign(a[:,i]-a[:,j])*np.sign(b[:,i]-b[:,j])).mean(axis=1)
 return np.stack((concord(x,v),concord(x,np.roll(v,2,axis=1)),concord(np.abs(x),v),concord(x,np.broadcast_to(np.arange(12),x.shape))),axis=1)
tmp=np.array([[1,2,-1,.5,-2,3,1,-1,-2,3,1,-6]])
vol=np.array([[2,1,1,1,1,1,3,2,2,2,2,2]])
a=features(tmp,vol)
assert a[0,0]!=0 and np.isclose(features(tmp[:,::-1],7*vol[:,::-1])[0,0],a[0,0])
def load(path,y):
 st=dt.datetime(y,1,1,tzinfo=dt.timezone.utc)
 n=(dt.datetime(y+1,1,1,tzinfo=dt.timezone.utc)-st).days*1440
 a=np.full((n,3),np.nan)
 with gzip.open(path,'rt') as f:
  for row in csv.DictReader(f):
   t=dt.datetime.fromisoformat(row['datetime_utc'])
   assert t.year==y and t.second==0 and t.utcoffset()==dt.timedelta(0)
   i=int((t-st).total_seconds())//60
   if i==n-1: continue # Do not parse a price closing outside this calendar year.
   assert np.isnan(a[i,0]);a[i]=float(row['open']),float(row['close']),float(row['volume'])
 ok=np.isfinite(a.reshape(-1,60,3)).all(axis=(1,2))
 a=a.reshape(-1,60,3)
 r=np.log(a[:,4::5,1]/a[:,::5,0])
 vol=a[:,:,2].reshape(-1,12,5).sum(axis=2)
 v=features(r[:-1],vol[:-1]); valid=ok[:-1]&ok[1:]
 ts=int(st.timestamp())+(np.arange(len(v))+2)*3600
 y=a[1:,-1,1]>a[:-1,-1,1]
 return ts[valid],v[valid],y[valid]
sets=[load(p,y) for p,y in zip(paths[:4],range(2013,2017))]
u,Z,y=load(paths[4],2021)
with np.load(paths[5],allow_pickle=False) as g:
 tt=g['t'];idx=np.searchsorted(u,tt);take=(idx<len(u))&(u[np.minimum(idx,len(u)-1)]==tt)
 i=idx[take]; a=g['cut'][take];h=g['prior'][take];ref=g['y'][take].astype(bool)
assert len(i)>8000
assert np.array_equal(ref,y[i]), (len(i),int(np.count_nonzero(ref!=y[i])))
y=ref;Z=Z[i];tst=tt[take];act=a>h
def ba(q): return float((q[y].mean()+(~q[~y]).mean())/2)
_,b=np.unique((tst+3*86400)//604800,return_inverse=True)
B=b.max()+1;ix=np.random.default_rng(20261214).integers(B,size=(2048,B))
def sumw(v):return np.bincount(b,weights=v,minlength=B)[ix].sum(axis=1)
n1=sumw(y);n0=sumw(~y);assert np.all(n1>0) and np.all(n0>0)


out=dict(train_by_year={str(y):len(Y) for y,(_,X,Y) in zip(range(2013,2017),sets)},monitor=len(y),baseline=ba(act),baseline_brier=float(((a-y)**2).mean()),fields={})
def fit(X,Y,j):
 m=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X[:,j:j+1],Y)
 return float(m.coef_[0,0]),m.predict_proba(Z[:,j:j+1])[:,1]
for j,k in [(0,'rank_signed'),(1,'rotation'),(3,'time')]:
 C,P=zip(*(fit(X,Y,j) for _,X,Y in sets)); P=np.array(P); votes=P>.5; V=votes.sum(axis=0)
 X=np.concatenate([q[1] for q in sets]);Y=np.concatenate([q[2] for q in sets])
 coef,pool=fit(X,Y,j)
 states={}
 for name,mask in [('unanimous',(V==0)|(V==4)),('majority',(V<=1)|(V>=3)),('pool',np.ones(len(y),dtype=bool))]:
  if name=='pool':p=pool;q=pool>.5
  else:
   support=votes==(V>2)[None,:]
   avg=(P*support).sum(axis=0)/support.sum(axis=0)
   p=np.where(mask,avg,a);q=np.where(mask,V>2,act)
   assert np.array_equal(q[~mask],act[~mask])
  delta=(q==y).astype(int)-(act==y).astype(int)
  ci=np.quantile(.5*(sumw(delta*y)/n1+sumw(delta*~y)/n0),[.025,.975])
  states[name]=dict(support=int(mask.sum()),score=ba(q),brier=float(((p-y)**2).mean()),ci95=ci.tolist(),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()))
 out['fields'][k]=dict(annual_coefficients=C,pool_coef=coef,arms=states)
print(json.dumps(out,indent=2))
