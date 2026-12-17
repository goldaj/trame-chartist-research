"""Retrospective gate; skip missing entries, never reopen the reserve."""
import csv,hashlib,io,json,sys,zipfile
from collections import defaultdict
from datetime import date,datetime,timezone
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

archive,root=map(Path,sys.argv[1:3])
def ts(d):return int(np.datetime64(d,'s').astype(int))
Y2020,Y2021,Y2022=map(ts,('2020-09-01','2021-01-01','2022-01-01'))
allowed={date(y,m,d) for y in (2020,2021) for m in range(1,13) if (y,m)>=(2020,9) for d in range(1,8)}
p=root/'exotic115/private_predictions.npz'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(p)
assert z['t'].max()<Y2022
points={}; excluded=set(); provenance={}
for day in sorted(allowed):
 f=archive/f'BTCUSDT-metrics-{day}.zip'
 if not f.exists():continue
 checksum=(archive/(f.name+'.CHECKSUM')).read_text().split()[0].lower()
 blob=f.read_bytes(); assert hashlib.sha256(blob).hexdigest()==checksum
 provenance[str(day)]=checksum
 with zipfile.ZipFile(io.BytesIO(blob)) as zip:
  assert len(zip.namelist())==1
  with zip.open(zip.namelist()[0]) as g:
   for row in csv.DictReader(io.TextIOWrapper(g)):
    when=datetime.fromisoformat(row['create_time']).replace(tzinfo=timezone.utc)
    assert when.date()==day and row['symbol']=='BTCUSDT'
    if when.minute or when.second or when.microsecond:continue
    stamp=int(when.timestamp())
    quantities=(float(row['sum_open_interest']),float(row['sum_open_interest_value']))
    raw=tuple(sorted(row.items()))
    if stamp in points and points[stamp][1]!=raw:excluded.add(stamp)
    else:points[stamp]=(quantities,raw)
for stamp in excluded:points.pop(stamp,None)
origin=z['t']-3600
features={}
for o in origin:
 if o<Y2020 or datetime.fromtimestamp(int(o),timezone.utc).date() not in allowed:continue
 if o-7200 not in points or o-10800 not in points:continue
 a,b=(np.asarray(points[o-k][0]) for k in (7200,10800))
 if np.all(np.isfinite(a)) and np.all(np.isfinite(b)) and np.all(a>0) and np.all(b>0):
  features[o]=np.log(a)-np.log(b)
m=np.isin(origin,list(features))
o=origin[m]; y=z['y'][m].astype(bool)
a=z['cut'][m]-z['prior'][m]; b=z['min15'][m]-z['prior'][m]
A=a>0; B=b>0; D=A!=B
train=o<Y2021; test=~train; tr=train&D; te=test&D
coverage=dict(verified_days=len(provenance),excluded_hourly_conflicts=len(excluded),n=[int(train.sum()),int(test.sum())],
 disagreement=[int(tr.sum()),int(te.sum())],archive_sha=provenance)
if train.sum()<400 or test.sum()<1000 or np.unique((B==y)[tr]).size<2:
 print(json.dumps(coverage|{'status':'coverage_below_protocol'},indent=2));sys.exit(0)
f=np.asarray([features[t] for t in o]); X=np.column_stack([np.abs(a),np.abs(b),A])
W=np.where(y[tr],train.sum()/ (2*y[train].sum()),train.sum()/(2*(~y[train]).sum()))
pred={}; p0=A[test]; Y=y[test]; mid=o[test]>=ts('2021-07-01')
for label,xx in [('price',X),('quantity',np.column_stack([X,f[:,0]])),('notional',np.column_stack([X,f[:,1]]))]:
 scale=StandardScaler().fit(xx[tr])
 fit=LogisticRegression(C=1,max_iter=500).fit(scale.transform(xx[tr]),(B==y)[tr],sample_weight=W)
 q=p0.copy()
 q[te[test]]=np.where(fit.predict_proba(scale.transform(xx[te]))[:,1]>.5,B[te],A[te])
 pred[label]=q
def ba(P,Y):return float((P[Y].mean()+(~P[~Y]).mean())/2)
rng=np.random.default_rng(20261217)
g=o[test]//86400
bins=[[np.flatnonzero((g==day)&h) for day in np.unique(g[h])] for h in (~mid,mid)]
assert min(map(len,bins))>=10
boot=[]
for _ in range(1000):
 i=np.concatenate([b[j] for b in bins for j in rng.integers(len(b),size=len(b))])
 if Y[i].any() and (~Y[i]).any():boot.append(i)
def delta(P,B):
 return dict(full=ba(P,Y)-ba(B,Y),half=[ba(P[k],Y[k])-ba(B[k],Y[k]) for k in (~mid,mid)],
  ci=np.quantile([ba(P[i],Y[i])-ba(B[i],Y[i]) for i in boot],[.025,.975]).tolist())
print(json.dumps(coverage|dict(status='tested',baseline=ba(p0,Y),day_counts=list(map(len,bins)),results={
 k:dict(ba=ba(P,Y),repairs=int(((P==Y)&(p0!=Y)).sum()),harms=int(((P!=Y)&(p0==Y)).sum()),
  versus_cut=delta(P,p0),versus_price=delta(P,pred['price'])) for k,P in pred.items()}),indent=2))
