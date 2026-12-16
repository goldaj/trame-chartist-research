# Derived from signed-trade-transfer.py; ridge, margins, threshold and features unchanged.
# Usage: python3 signed-trade-april-july-transfer.py CUT_root capture_dir manifest.json
import csv, datetime as dt, gzip, hashlib, json, pathlib, sys
import numpy as np
from decimal import Decimal
src=pathlib.Path(sys.argv[1]); quote=pathlib.Path(sys.argv[2])
manifest=json.loads(pathlib.Path(sys.argv[3]).read_text())
cohort=['2019-11-01','2020-04-01','2020-07-01','2021-04-01','2021-07-01']
assert set(manifest)==set(cohort)
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
ref=src/'exotic115/private_predictions.npz';assert sha(ref)=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(ref,allow_pickle=False) as d:t,y,cut,prior=[d[z] for z in ('t','y','cut','prior')]
assert len(t)==43800 and np.max(t)<1640995200
by={v:i for i,v in enumerate(t)}
def edge(a,b):
 return (b[1] if b[0]>=a[0] else 0)-(a[1] if b[0]<=a[0] else 0)-(b[3] if b[2]<=a[2] else 0)+(a[3] if b[2]>=a[2] else 0)
X=[];idx=[];yr=[];dates=[];hsh={};trade_hashes={};trade_stats={}
for date in cohort:
 year=int(date[:4]); day=int(dt.datetime.fromisoformat(date).replace(tzinfo=dt.timezone.utc).timestamp())
 f=quote/f'{date}-quotes.gz'; assert 0 < f.stat().st_size <= 50_000_000
 hsh[date]=sha(f); assert hsh[date]==manifest[date]['quotes']
 N=np.zeros((24,2));A=N.copy();F=N.copy();L=N.copy();prev=None;last=None;last_i=None
 with gzip.open(f,'rt',newline='') as h:
  rd=csv.reader(h);assert next(rd)==['exchange','symbol','timestamp','local_timestamp','ask_amount','ask_price','bid_price','bid_amount']
  for z in rd:
   assert z[:2]==['bitmex','XBTUSD']
   loc=int(z[3]);i,j=divmod(loc-day*10**6,3600*10**6);assert 0<=i<24 and (last is None or loc>=last)
   last=loc
   a,b,c,d=Decimal(z[6]),int(z[7]),Decimal(z[5]),int(z[4]);assert 0<a<=c and b>=0 and d>=0
   row=(a,b,c,d)
   for k,m in enumerate([60,300]):
    if j>=(3600-m)*10**6: continue
    L[i,k]=j/1e6;N[i,k]+=1
    if last_i==i and prev is not None:
     x=edge(prev,row);F[i,k]+=x;A[i,k]+=abs(x)
   prev=row;last_i=i
 off=quote/f'{date}-trades.gz'; assert 0 < off.stat().st_size <= 50_000_000
 trade_hashes[date]=sha(off); assert trade_hashes[date]==manifest[date]['trades']
 TF=np.zeros((24,2));TV=TF.copy();TC=TF.copy();count=0;lt=None;different=0
 with gzip.open(off,'rt',newline='') as h:
  rd=csv.reader(h);assert next(rd)==['exchange','symbol','timestamp','local_timestamp','id','side','price','amount']
  for z in rd:
   assert z[:2]==['bitmex','XBTUSD'] and z[5] in ('buy','sell')
   t0,loc=int(z[2]),int(z[3]);i,j=divmod(loc-day*10**6,3600*10**6);assert 0<=i<24 and (lt is None or loc>=lt)
   lt=loc;different+=t0!=loc;count+=1
   a=float(z[7]);assert np.isfinite(a) and a>0
   for k,m in enumerate([60,300]):
    if j>=(3600-m)*10**6: continue
    TF[i,k]+=a if z[5]=='buy' else -a;TV[i,k]+=a;TC[i,k]+=1
 trade_stats[date]={'records':count,'independent_clocks':different,'bytes':off.stat().st_size}
 assert TV.min()>0
 for i in range(24):
  # Capture hour ends at o. The pinned panel uses origin o=t−3600, not t.
  o=day+3600*(i+1);target=o+3600;assert target in by and N[i].min()>0 and max(L[i])<3600
  idx.append(by[target]);yr.append(year);dates.append(date)
  X.append([np.log1p(N[i,0]),np.log1p(A[i,0]),L[i,0]/3600,F[i,0]/max(A[i,0],1),F[i,1]/max(A[i,1],1),TF[i,0]/TV[i,0],TF[i,1]/TV[i,1]])
X=np.array(X);yr=np.array(yr);dates=np.array(dates);Y=y[idx].astype(bool);Q=cut[idx];P=prior[idx];refd=Q>=P;tr=yr==2019; test=~tr
def fit(cols):
 A=X[:,cols];u=A[tr].mean(0);sd=np.maximum(A[tr].std(0),1e-8);Z=(A-u)/sd;Z0=Z[tr]
 b=np.linalg.solve(Z0.T@Z0/len(Z0)+.1*np.eye(len(cols)),Z0.T@(Y[tr].astype(float)-Q[tr])/len(Z0))
 return np.clip(Q+.25*Z@b,0,1)
models={'cut':Q,'freshness_activity':fit([0,1,2]),'ofi_1min_margin':fit([0,1,2,3]),'ofi_5min_margin':fit([0,1,2,4]),'trades_1min_margin':fit([0,1,2,5]),'trades_5min_margin':fit([0,1,2,6]),'both_1min_margin':fit([0,1,2,3,5])}
out={'cohort':cohort,'hashes':hsh,'trade_hashes':trade_hashes,'trade_stats':trade_stats,'training':int(tr.sum()),'test':int(test.sum()),'arms':{}}
for k,z in models.items():
 pred=z>=P;row={}
 for h,m in [('2020-21',test),('2020',yr==2020),('2021',yr==2021)]+[(d,dates==d) for d in cohort[1:]]:
  w=(pred==Y)&m;a=int((Y&m).sum());b=int((~Y&m).sum())
  row[h]={'n':int(m.sum()),'up':a,'down':b,'ba':float((sum(w&Y)/a+sum(w&~Y)/b)/2) if a and b else None,
    'flips':int(sum((pred!=refd)&m)),'repairs':int(sum(w&(refd!=Y))),'harms':int(sum((pred!=Y)&(refd==Y)&m))}
 out['arms'][k]=row
print(json.dumps(out,indent=2,sort_keys=True))


