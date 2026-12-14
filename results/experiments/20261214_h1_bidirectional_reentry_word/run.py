import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
shas=['c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]==shas
def features(w):
 r=np.where((w[:,1:]==0)&(w[:,:-1]!=0),w[:,:-1],0)
 f=np.take_along_axis(r,np.argmax(r!=0,axis=1)[:,None],axis=1).ravel()
 assert np.all((f==0)==(np.count_nonzero(r,axis=1)==0))
 strict=f*np.any(r*f[:,None]<0,axis=1)
 weak=f*(np.count_nonzero(r,axis=1)>=2)
 return np.stack((strict,f,weak,w.mean(axis=1)),axis=1)
f=features(np.array([[1,0,-1,0,1,-1],[1,0,1,0,-1,-1]]))
assert f[0,0]!=f[1,0] and np.allclose(f[0,1:],f[1,1:])
def load(path,y):
 st=dt.datetime(y,1,1,tzinfo=dt.timezone.utc)
 n=(dt.datetime(y+1,1,1,tzinfo=dt.timezone.utc)-st).days*1440
 a=np.full((n,4),np.nan)
 with gzip.open(path,'rt') as f:
  for row in csv.DictReader(f):
   t=dt.datetime.fromisoformat(row['datetime_utc'])
   assert t.year==y and t.second==0 and t.utcoffset()==dt.timedelta(0)
   i=int((t-st).total_seconds())//60
   if i==n-1: continue # Do not parse a price closing outside this calendar year.
   assert np.isnan(a[i,0]);a[i]=float(row['open']),float(row['high']),float(row['low']),float(row['close'])
 ok=np.isfinite(a.reshape(-1,60,4)).all(axis=(1,2))
 a=a.reshape(-1,60,4)
 closes=a[1:-1,4::5,3]
 hi=np.max(a[:-2,:,1],axis=1)[:,None];lo=np.min(a[:-2,:,2],axis=1)[:,None]
 w=(closes>hi).astype(int)-(closes<lo).astype(int)
 v=features(w);valid=ok[:-2]&ok[1:-1]&ok[2:]
 ts=int(st.timestamp())+(np.arange(len(v))+3)*3600
 y=a[2:,-1,3]>a[1:-1,-1,3]
 return ts[valid],v[valid],y[valid]
t,X,Y=load(paths[0],2016)
u,Z,y=load(paths[1],2021)
with np.load(paths[2],allow_pickle=False) as g:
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
out=dict(train=len(Y),monitor=len(y),baseline=ba(act),baseline_brier=float(((a-y)**2).mean()),arms={})
for j,k in enumerate(['opposite_reentry','first_reentry','two_reentries_any','net_occupation']):
 m=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X[:,j:j+1],Y)
 p=m.predict_proba(Z[:,j:j+1])[:,1];q=p>.5
 delta=(q==y).astype(int)-(act==y).astype(int)
 ci=np.quantile(.5*(sumw(delta*y)/n1+sumw(delta*~y)/n0),[.025,.975])
 out['arms'][k]=dict(train_support=int(np.count_nonzero(X[:,j])),monitor_support=int(np.count_nonzero(Z[:,j])),coef=float(m.coef_[0,0]),score=ba(q),brier=float(((p-y)**2).mean()),ci95=ci.tolist(),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()))
print(json.dumps(out,indent=2))
