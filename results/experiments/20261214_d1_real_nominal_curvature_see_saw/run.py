import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
shas=['c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths[:3]]==shas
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
 v=np.sign(a[:-1,-1,1]-a[:-1,0,0]); valid=ok[:-1]&ok[1:]
 ts=int(st.timestamp())+(np.arange(len(v))+2)*86400
 y=a[1:,-1,1]>a[:-1,-1,1]
 return ts[valid],v[valid],y[valid]

from decimal import Decimal
import xml.etree.ElementTree as ET
NS='{http://schemas.microsoft.com/ado/2007/08/dataservices}'
k0=dt.datetime(2021,12,6,tzinfo=dt.timezone.utc).timestamp()
def fetch(p,sha,y,prefix):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
 d={}
 for q in ET.parse(p).getroot().iter():
  if not q.tag.endswith('}properties'):continue
  t=dt.datetime.fromisoformat(q.findtext(NS+'NEW_DATE')[:10]+'T00:00:00+00:00')
  assert t.year==y
  if t.timestamp()>=k0:continue
  v=[q.findtext(NS+f'{prefix}_{j}YEAR') for j in (5,10,30)]
  if not all(v):continue
  assert t not in d
  d[t]=[int(Decimal(x)*100) for x in v]
 return d
def macro(real,nom,origin):
 k=sorted(set(real)&set(nom))
 A=np.array([int(t.timestamp())+172800 for t in k[1:]],dtype=np.int64)
 def bow(d):
  x=np.diff(np.asarray([d[t] for t in k]),axis=0)
  return 25*x[:,1]-20*x[:,0]-5*x[:,2]
 r=bow(real);n=bow(nom);opp=np.where(r*n<0,np.sign(r),0)
 row=np.searchsorted(A,origin,side='right')-1
 I=np.clip(row,1,len(A)-1)
 ok=(row>=1)&(origin==A[I])
 return ok,I,np.stack([np.sign(r[I]),np.sign(n[I]),np.sign(n[I]-r[I]),opp[I],opp[I-1]],axis=1)
xt,bs,y0=load(paths[0],2016)
vt,bv,y1=load(paths[1],2021)
t,i,A=macro(fetch(paths[3],"88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29",2016,"TC"),
 fetch(paths[5],"a642d27190edc3300d129e7d438f89aaadb8e710b2f19f5a67d4f41be7af81f1",2016,"BC"),xt-86400)
v,j,B=macro(fetch(paths[4],"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004",2021,"TC"),
 fetch(paths[6],"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef",2021,"BC"),vt-86400)
with np.load(paths[2],allow_pickle=False) as g:
 tt=g['t'];idx=np.searchsorted(vt,tt);r=np.minimum(idx,len(vt)-1)
 ok=(idx<len(vt))&(vt[r]==tt)&v[r]; J=r[ok]; h=g['prior'][ok];p0=g['additive'][ok]; y=g['y'][ok].astype(bool)
assert np.array_equal(y,y1[J]) and len(y)>200
act=p0>h
n=len(J)
_,bu=np.unique((vt[J]+3*86400)//604800,return_inverse=True)
Bmax=bu.max()+1;ix=np.random.default_rng(20261214).integers(Bmax,size=(2048,Bmax))
def sumw(v):return np.bincount(bu,weights=v,minlength=Bmax)[ix].sum(axis=1)
n1=sumw(y);n0=sumw(~y);assert np.all(n1>0) and np.all(n0>0)
def ba(q):return float((q[y].mean()+(~q[~y]).mean())/2)
def arms(b,c):return [b[:,None]]+[np.c_[b,c[:,i]] for i in range(5)]
out=dict(train=int(t.sum()),train_active=int(np.count_nonzero(A[t,3])),monitor=n,monitor_active=int(np.count_nonzero(B[J,3])),
 baseline=ba(act),baseline_brier=float(((p0-y)**2).mean()),arms={})
for k,X,Z in zip(['btc','real_bow','nom_bow','comp_proxy','opposition','stale'],arms(bs,A),arms(bv,B)):
 m=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X[t],y0[t])
 p=m.predict_proba(Z[J])[:,1];q=p>.5
 if k=='btc':btc=q.copy()
 delta=(q==y).astype(int)-(act==y).astype(int)
 ci=np.quantile(.5*(sumw(delta*y)/n1+sumw(delta*~y)/n0),[.025,.975])
 out['arms'][k]=dict(score=ba(q),brier=float(((p-y)**2).mean()),changed_vs_BTC=int((q!=btc).sum()),ci95=ci.tolist(),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()))
print(json.dumps(out,indent=2))
