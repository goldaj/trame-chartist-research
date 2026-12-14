import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
shas=['c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths[:3]]==shas
def load(path,y):
 st=dt.datetime(y,1,1,tzinfo=dt.timezone.utc)
 n=(dt.datetime(y+1,1,1,tzinfo=dt.timezone.utc)-st).days*1440
 a=np.full((n,2),np.nan)
 with gzip.open(path,'rt') as f:
  for row in csv.DictReader(f):
   t=dt.datetime.fromisoformat(row['datetime_utc'])
   assert t.year==y and t.second==0 and t.utcoffset()==dt.timedelta(0)
   i=int((t-st).total_seconds())//60
   if i==n-1: continue # Do not parse a price closing outside this calendar year.
   assert np.isnan(a[i,0]);a[i]=float(row['open']),float(row['close'])
 ok=np.isfinite(a.reshape(-1,60,2)).all(axis=(1,2))
 a=a.reshape(-1,60,2)
 r=np.log(a[:,4::5,1]/a[:,::5,0])
 v=np.sign(a[:-1,-1,1]-a[:-1,0,0]); valid=ok[:-1]&ok[1:]
 ts=int(st.timestamp())+(np.arange(len(v))+2)*3600
 y=a[1:,-1,1]>a[:-1,-1,1]
 return ts[valid],v[valid],y[valid]

from decimal import Decimal
import xml.etree.ElementTree as ET
NS='{http://schemas.microsoft.com/ado/2007/08/dataservices}'
k0=dt.datetime(2021,12,6,tzinfo=dt.timezone.utc).timestamp()
def macro(path, year, origin, sha):
 assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
 d={}
 for q in ET.parse(path).getroot().iter():
  if not q.tag.endswith('}properties'):continue
  t=dt.datetime.fromisoformat(q.findtext(NS+'NEW_DATE')[:10]+'T00:00:00+00:00')
  assert t.year==year
  if t.timestamp()>=k0:continue
  v=[q.findtext(NS+f'TC_{j}YEAR') for j in (5,7,10,20,30)]
  if not all(v):continue
  assert t not in d
  d[t]=[int(Decimal(x)*100) for x in v]
 keys=sorted(d)
 A=np.array([int(t.timestamp())+108000 for t in keys[1:]],dtype=np.int64)
 x=np.diff(np.array([d[k] for k in keys]),axis=0)
 mid=x[:,2]
 others=x[:,[0,1,3,4]]
 def extreme(g):
  return (mid-others.max(axis=1)>g).astype(int)-(others.min(axis=1)-mid>g).astype(int)
 sig=np.sign(mid);opp=extreme(2);nom=extreme(0)
 row=np.searchsorted(A,origin,side='right')-1
 I=np.clip(row,1,len(A)-1)
 ok=(row>=1)&(origin-A[I]<86400)&(origin>=A[I])
 return ok,I,np.stack([sig[I],opp[I],nom[I],opp[I-1]],axis=1)
xt,bs,y0=load(paths[0],2016)
vt,bv,y1=load(paths[1],2021)
t,i,A=macro(paths[3],2016,xt-3600,"88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29")
v,j,B=macro(paths[4],2021,vt-3600,"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
with np.load(paths[2],allow_pickle=False) as g:
 tt=g['t'];idx=np.searchsorted(vt,tt);r=np.minimum(idx,len(vt)-1)
 ok=(idx<len(vt))&(vt[r]==tt)&v[r]; J=r[ok]; h=g['prior'][ok];p0=g['cut'][ok]; y=g['y'][ok].astype(bool)
assert np.array_equal(y,y1[J]) and len(y)>4500
act=p0>h
n=len(J)
_,bu=np.unique((vt[J]+3*86400)//604800,return_inverse=True)
Bmax=bu.max()+1;ix=np.random.default_rng(20261214).integers(Bmax,size=(2048,Bmax))
def sumw(v):return np.bincount(bu,weights=v,minlength=Bmax)[ix].sum(axis=1)
n1=sumw(y);n0=sumw(~y);assert np.all(n1>0) and np.all(n0>0)
def ba(q):return float((q[y].mean()+(~q[~y]).mean())/2)
def arms(b,c):return [b[:,None],np.c_[b,c[:,0]],np.c_[b,c[:,1]],np.c_[b,c[:,2]],np.c_[b,c[:,3]]]
out=dict(train_hours=int(t.sum()),train_editions=len(set(i[t])),train_active_editions=len(set(i[t&(A[:,1]!=0)])),
 monitor_hours=n,monitor_editions=len(set(j[J])),monitor_active_editions=len(set(j[J][B[J,1]!=0])),
 monitor_active_hours=int(np.count_nonzero(B[J,1])),train_directions=[len(set(i[t&(A[:,1]==s)])) for s in (-1,1)],monitor_directions=[len(set(j[J][B[J,1]==s])) for s in (-1,1)],monitor_no_margin_editions=len(set(j[J][B[J,2]!=0])),baseline=ba(act),baseline_brier=float(((p0-y)**2).mean()),arms={})
for k,X,Z in zip(['btc','real10','robust_extreme','nominal_extreme','stale'],arms(bs,A),arms(bv,B)):
 m=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X[t],y0[t])
 p=m.predict_proba(Z[J])[:,1];q=p>.5
 if k=='btc': btc_dec=q.copy()
 delta=(q==y).astype(int)-(act==y).astype(int)
 ci=np.quantile(.5*(sumw(delta*y)/n1+sumw(delta*~y)/n0),[.025,.975])
 out['arms'][k]=dict(decisions_vs_btc=int((q!=btc_dec).sum()),score=ba(q),brier=float(((p-y)**2).mean()),ci95=ci.tolist(),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()))
print(json.dumps(out,indent=2))
