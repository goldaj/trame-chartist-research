import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
shas=['c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]==shas
def features(x,v):
 a,b=x[:,:6],x[:,6:][:,::-1]
 def voices(z):
  a0,b0=z[:,:6],z[:,6:][:,::-1]
  return (a0>b0)*np.sign(a),(b0>a0)*np.sign(b)
 ae,be=voices(v);aa,bb=voices(np.abs(x))
 q=be-ae
 return np.stack((q.mean(axis=1),(ae+be).mean(axis=1),(bb-aa).mean(axis=1),(q*np.array([-1,1,-1,1,-1,1])).mean(axis=1)),axis=1)
tmp=np.array([[1,2,-1,.5,-2,3,1,-1,-2,3,1,-6]])
vol=np.array([[2,1,1,1,1,1,3,2,2,2,2,2]])
p=features(tmp,vol);q=features(tmp[:,::-1],vol[:,::-1])
assert p[0,0]!=0 and np.allclose(p,q*np.array([-1,1,-1,-1]))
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
 ok=np.isfinite(a.reshape(-1,1440,3)).all(axis=(1,2))
 a=a.reshape(-1,1440,3)
 r=np.log(a[:,119::120,1]/a[:,::120,0])
 vol=a[:,:,2].reshape(-1,12,120).sum(axis=2)
 v=features(r[:-1],vol[:-1]); valid=ok[:-1]&ok[1:]
 ts=int(st.timestamp())+(np.arange(len(v))+2)*86400
 y=a[1:,-1,1]>a[:-1,-1,1]
 return ts[valid],v[valid],y[valid]
t,X,Y=load(paths[0],2016)
u,Z,y=load(paths[1],2021)
with np.load(paths[2],allow_pickle=False) as g:
 tt=g['t'];idx=np.searchsorted(u,tt);take=(idx<len(u))&(u[np.minimum(idx,len(u)-1)]==tt)
 i=idx[take]; a=g['additive'][take];h=g['prior'][take];ref=g['y'][take].astype(bool)
assert len(i)>350
assert np.array_equal(ref,y[i]), (len(i),int(np.count_nonzero(ref!=y[i])))
y=ref;Z=Z[i];tst=tt[take];act=a>h
def ba(q): return float((q[y].mean()+(~q[~y]).mean())/2)
_,b=np.unique((tst+3*86400)//604800,return_inverse=True)
B=b.max()+1;ix=np.random.default_rng(20261214).integers(B,size=(2048,B))
def sumw(v):return np.bincount(b,weights=v,minlength=B)[ix].sum(axis=1)
n1=sumw(y);n0=sumw(~y);assert np.all(n1>0) and np.all(n0>0)
out=dict(train=len(Y),monitor=len(y),baseline=ba(act),baseline_brier=float(((a-y)**2).mean()),arms={})
for j,k in enumerate(['turnover','no_location','return_magnitude','permutation']):
 m=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X[:,j:j+1],Y)
 p=m.predict_proba(Z[:,j:j+1])[:,1];q=p>.5
 delta=(q==y).astype(int)-(act==y).astype(int)
 ci=np.quantile(.5*(sumw(delta*y)/n1+sumw(delta*~y)/n0),[.025,.975])
 out['arms'][k]=dict(coef=float(m.coef_[0,0]),score=ba(q),brier=float(((p-y)**2).mean()),ci95=ci.tolist(),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()))
print(json.dumps(out,indent=2))
