import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
shas=['c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]==shas
def features(t,x,v,M):
 hour=t//3600%24
 def ratio(i):
  med=M[i]
  return np.divide(v,med,out=np.zeros_like(v),where=med>0)
 curr=ratio(hour);lag=ratio((hour+12)%24)
 sa,sb=np.sign(x[:,:6]),np.sign(x[:,6:][:,::-1])
 def vote(z,loc=True):
  a,b=z[:,:6],z[:,6:][:,::-1]
  L=(a>b)*sa;R=(b>a)*sb
  return (R-L if loc else R+L).mean(axis=1)
 return np.stack((vote(curr),vote(v),vote(curr,False),vote(lag)),axis=1)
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
 vol=a[:,:,2].reshape(-1,12,5).sum(axis=2);assert np.all(vol[np.isfinite(vol)]>=0)
 v=(r[:-1],vol[:-1]); valid=ok[:-1]&ok[1:]
 ts=int(st.timestamp())+(np.arange(len(r)-1)+2)*3600
 y=a[1:,-1,1]>a[:-1,-1,1]
 return ts[valid],tuple(x[valid] for x in v),y[valid]
t,(r,s),Y=load(paths[0],2016)
u,(rr,ss),y=load(paths[1],2021)
t0=t-3600;u0=u-3600
med=np.stack([np.median(s[t0//3600%24==h],axis=0) for h in range(24)])
assert np.all(np.isfinite(med))
X=features(t0,r,s,med)
Z=features(u0,rr,ss,med)
alt=ss.copy();alt[-10:]*=13
assert np.array_equal(Z[:-10],features(u0,rr,alt,med)[:-10])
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
out=dict(zero_slot_medians=int((med==0).sum()),train=len(Y),monitor=len(y),baseline=ba(act),baseline_brier=float(((a-y)**2).mean()),arms={})
for j,k in enumerate(['relative_volume','raw_volume','without_order','wrong_clock']):
 m=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X[:,j:j+1],Y)
 p=m.predict_proba(Z[:,j:j+1])[:,1];q=p>.5
 delta=(q==y).astype(int)-(act==y).astype(int)
 ci=np.quantile(.5*(sumw(delta*y)/n1+sumw(delta*~y)/n0),[.025,.975])
 out['arms'][k]=dict(coef=float(m.coef_[0,0]),score=ba(q),brier=float(((p-y)**2).mean()),ci95=ci.tolist(),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()))
print(json.dumps(out,indent=2))
