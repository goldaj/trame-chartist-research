"""J+1 transfer on a pinned broker equity or energy quote archive."""
import csv,datetime as dt,gzip,hashlib,io,json,sys,zipfile
from pathlib import Path
import numpy as np
z=Path(sys.argv[1])
asset=sys.argv[2]
ids={
"sp500":("f65d2c69b68d5b5c23adf30cf1386585d7e6a339d715c02c6a26c30e961007ed","HISTDATA_SPXUSD_BID_QUOTE"),
"brent":("52584830fccbce0dfaaf8fb492c63ddd55292b545ee3a2840eaaa20020fcd82c","HISTDATA_BCOUSD_BID_QUOTE")}
digest,ins=ids[asset]
assert hashlib.sha256(z.read_bytes()).hexdigest()==digest
UTC=dt.timezone.utc
end=dt.datetime(2022,1,1,tzinfo=UTC)
first=dt.datetime(2011,1,1,16,tzinfo=UTC)
hour=dt.timedelta(hours=1); day=24*hour
close={};op={};flat={}
with zipfile.ZipFile(z) as f:
 n=f"derived_h1/{ins}_H1.csv.gz"
 with f.open(n) as compressed,gzip.GzipFile(fileobj=compressed) as q,io.TextIOWrapper(q,encoding="utf-8") as s:
  for row in csv.DictReader(s):
   t=dt.datetime.fromisoformat(row["close_time_utc"])
   if t>=end:break
   assert row["instrument_id"]==ins and not row["available_at_utc"]
   assert t not in close
   close[t]=float(row["close"]);op[t]=float(row["open"])
   flat[t]=len({row["open"],row["high"],row["low"],row["close"]})==1
x=[]; w=[]; ordered=[]; shuffled=[];labels=[]; times=[]; excluded=0;missing=0;ties=0
perm=np.random.default_rng(81531).permutation(24)
def token(r):
 a=r[:-2]*r[1:-1]*r[2:]
 mass=np.abs(r[:-2])+np.abs(r[1:-1])+np.abs(r[2:])
 return np.dot(np.sign(a),mass)/max(mass.sum(),1e-12)
import bisect
slots=sorted(close);dailys=[s for s in slots if s.hour==15 and s.weekday()<5]
t=first
while t+day<end:
 if t.weekday()<4:
  cut=t-hour
  ii=bisect.bisect_right(slots,cut); jj=bisect.bisect_right(dailys,cut)
  span=slots[max(0,ii-24):ii]
  past=dailys[max(0,jj-8):jj]
  if len(span)<24 or len(past)<8 or span[0]<cut-5*day or sum(not flat[s] for s in span)<12:
   excluded+=1;t+=day;continue
  if t not in close or t+day not in close:
   missing+=1;t+=day;continue
  # Known bars only. H1 open-to-close moves avoid fictitious returns across
  # missing hours. The last 24 observed bars can span multiple sessions.
  r=np.log([close[s]/op[s] for s in span]);r/=max(np.abs(r).sum(),1e-12)
  d=np.diff(np.log([close[s] for s in past]))[::-1]
  x.append([d[0],d[:3].sum(),d.sum(),np.abs(d).mean(),np.sign(d).mean()])
  w.append(r.sum());ordered.append(token(r));shuffled.append(token(r[perm]))
  yy=close[t+day]-close[t];ties+=int(yy==0);labels.append(yy>0);times.append(t)
 t+=day
x,w,ordered,shuffled,labels=map(np.asarray,(x,w,ordered,shuffled,labels))
year=np.array([t.year for t in times]);tr=year<=2016;mo=~tr
def fit(F,off):
 sd=np.maximum(F[tr].std(0),1e-12);A=np.c_[np.ones(len(F)),(F-F[tr].mean(0))/sd]
 a=A[tr];o=off[tr]; y=labels[tr]
 b=np.zeros(A.shape[1])
 # Convex ridge-logistic Newton iterations; unpenalized intercept.
 penalty=np.r_[0,np.full(a.shape[1]-1,.1)]
 for _ in range(30):
  p=1/(1+np.exp(-np.clip(o+a@b,-40,40)))
  step=np.linalg.solve((a.T*(p*(1-p)))@a/len(p)+np.diag(penalty),a.T@(p-y)/len(p)+penalty*b)
  b-=step
  if max(abs(step))<1e-10:break
 assert max(abs(step))<1e-7
 return off+A@b
base=fit(x,np.zeros(len(x)))
prior=labels[tr].mean();l=np.log(prior/(1-prior))
pred={"price":base>l,"net":fit(w[:,None],base)>l}
for key,a in [("ordered",ordered),("permuted",shuffled)]:
 pred[key]=fit(np.c_[w,a,a*(base-l)],base)>l
y=labels[mo];b=pred["price"][mo]
days=np.array([t.toordinal() for t in times])[mo]
_,idx=np.unique(days//7,return_inverse=True)
D=np.stack([np.bincount(idx,weights=y==c) for c in (True,False)])
ix=np.random.default_rng(2026121805).integers(0,D.shape[1],size=(1200,D.shape[1]))
def ba(x,y):return float((x[y].mean()+(~x[~y]).mean())/2)
def evaluation(p):
 p=p[mo]; delta=(p==y).astype(int)-(b==y)
 A=np.stack([np.bincount(idx,weights=delta*(y==c)) for c in (True,False)])
 ci=np.quantile((A[:,ix].sum(2)/D[:,ix].sum(2)).mean(0),[.025,.975])
 return dict(ba=ba(p,y),ci=ci.tolist(),repairs=int((delta>0).sum()),harms=int((delta<0).sum()),
  annual={str(k):ba(p[year[mo]==k],y[year[mo]==k]) for k in sorted(set(year[mo]))})
print(json.dumps(dict(train=int(tr.sum()),monitor=int(mo.sum()),excluded_by_prior_flat=excluded,
missing_origin_or_target=missing,ties_all=ties, monitor_class_counts=[int(y.sum()),int((~y).sum())],rows={k:evaluation(v) for k,v in pred.items()}),indent=2))
