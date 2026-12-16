import csv, datetime as dt, gzip, hashlib, json, pathlib, sys
import numpy as np
from decimal import Decimal
src=pathlib.Path(sys.argv[1]); quote=pathlib.Path(sys.argv[2])
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
ref=src/'exotic115/private_predictions.npz';assert sha(ref)=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(ref,allow_pickle=False) as d:t,y,cut,prior=[d[z] for z in ('t','y','cut','prior')]
assert len(t)==43800 and np.max(t)<1640995200
by={v:i for i,v in enumerate(t)}
def edge(a,b):
 return (b[1] if b[0]>=a[0] else 0)-(a[1] if b[0]<=a[0] else 0)-(b[3] if b[2]<=a[2] else 0)+(a[3] if b[2]>=a[2] else 0)
X=[];idx=[];yr=[];hsh={}
for year,size in [(2019,25341412),(2020,15147060),(2021,10051442)]:
 day=int(dt.datetime(year,11,1,tzinfo=dt.timezone.utc).timestamp())
 f=quote/f'tardis-{year}-complete.gz';assert f.stat().st_size==size
 hsh[year]=sha(f);assert hsh[year]=={"2019":"b422e1082584db034ad7cfd25559dd7438f665b1cc1d9c531f39911f98f734a0","2020":"f529a99b99a580f87110f54a846e3363c625ee9b0165a8664c2ba0901dc408a8","2021":"cd2987f5a3ef2b5a4cba53362bd2e1a2ae1e35945e420defa49280e81bcc4fdb"}[str(year)]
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
 for i in range(24):
  # Capture hour ends at o. The pinned panel uses origin o=t−3600, not t.
  o=day+3600*(i+1);target=o+3600;assert target in by and N[i].min()>0 and max(L[i])<3600
  idx.append(by[target]);yr.append(year)
  X.append([np.log1p(N[i,0]),np.log1p(A[i,0]),L[i,0]/3600,F[i,0]/max(A[i,0],1),F[i,1]/max(A[i,1],1)])
X=np.array(X);yr=np.array(yr);Y=y[idx].astype(bool);Q=cut[idx];P=prior[idx];refd=Q>=P;tr=yr==2019; test=~tr
def fit(cols):
 A=X[:,cols];u=A[tr].mean(0);sd=np.maximum(A[tr].std(0),1e-8);Z=(A-u)/sd;Z0=Z[tr]
 b=np.linalg.solve(Z0.T@Z0/len(Z0)+.1*np.eye(len(cols)),Z0.T@(Y[tr].astype(float)-Q[tr])/len(Z0))
 return np.clip(Q+.25*Z@b,0,1)
models={'cut':Q,'freshness_activity':fit([0,1,2]),'ofi_1min_margin':fit([0,1,2,3]),'ofi_5min_margin':fit([0,1,2,4])}
out={'hashes':hsh,'training':int(tr.sum()),'test':int(test.sum()),'arms':{}}
for k,z in models.items():
 pred=z>=P;row={}
 for h,m in [('2020-21',test),('2020',yr==2020),('2021',yr==2021)]:
  w=(pred==Y)&m;a=int((Y&m).sum());b=int((~Y&m).sum())
  row[h]={'n':int(m.sum()),'up':a,'down':b,'ba':float((sum(w&Y)/a+sum(w&~Y)/b)/2),
    'flips':int(sum((pred!=refd)&m)),'repairs':int(sum(w&(refd!=Y))),'harms':int(sum((pred!=Y)&(refd==Y)&m))}
 out['arms'][k]=row
print(json.dumps(out,indent=2,sort_keys=True))
