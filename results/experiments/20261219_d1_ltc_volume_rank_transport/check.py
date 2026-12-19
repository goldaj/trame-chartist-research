import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal as D
from statistics import median
import numpy as np
p=Path(sys.argv[1]); day=86400
data=[]
for year in (2018,2019):
 f=p/f"{year}.json";raw=f.read_bytes();a=json.loads(raw)["data"]; assert a["pair"]=="LTC/USD"
 begin=int(datetime(year,1,1,tzinfo=timezone.utc).timestamp())
 end=int(datetime(year+1,1,1,tzinfo=timezone.utc).timestamp())
 d={}
 for r in a["ohlc"]:
  t=int(r["timestamp"])
  z=tuple(D(r[k]) for k in ("open","high","low","close","volume"))
  assert z[2]>0 and z[2]<=min(z[0],z[3])<=max(z[0],z[3])<=z[1] and z[4]>=0
  if t in d: assert d[t]==z
  d[t]=z
 expected=set(range(begin,end,day));print(year,len(d),len(expected-set(d)),len(set(d)-expected),len(a["ohlc"])-len(d),hashlib.sha256(raw).hexdigest())
 assert set(d)==expected
 data.extend((t,d[t][3],d[t][4]) for t in sorted(d))
def ret(i):return data[i][1]/data[i-1][1]-1
def vol(i):return int(data[i][2]>median(data[k][2] for k in range(i-23,i)))
train=[];test=[]
for i in range(30,len(data)-1):
 t=data[i][0];dt=datetime.fromtimestamp(t,timezone.utc);nxt=datetime.fromtimestamp(data[i+1][0],timezone.utc)
 if dt.year!=nxt.year:continue
 a=int(ret(i)>0);v=vol(i);old=vol(i-7)
 amp=int(abs(ret(i))>median(abs(ret(k)) for k in range(i-23,i)))
 y=int(data[i+1][1]>data[i][1])
 (train if dt.year==2018 else test).append((dt.month,y,a,v,old,amp))
Y=np.array([r[1] for r in test])
def decide(col):
 a=np.ones(4,dtype=int);n=np.full(4,2,dtype=int)
 for x in train:
  i=2*x[2]+x[col];a[i]+=x[1];n[i]+=1
 k=np.array([2*x[2]+x[col] for x in test]);return (2*a[k]>n[k]).astype(int)
ps=[decide(c) for c in (3,4,5)]+[np.array([r[2] for r in test])]
def ba(y,p): return .5*(np.mean(p[y==0]==0)+np.mean(p[y==1]==1))
print("sizes_and_positive",len(train),len(test),int(Y.sum()))
print("BA", [round(100*ba(Y,x),6) for x in ps])
mask=np.array([r[0] for r in test])<=6
for m in (mask,~mask):
 print("half",int(m.sum()),[round(100*ba(Y[m],x[m]),6) for x in ps])
for j in range(1,4):
 print("changes_repairs_harms",j,int((ps[0]!=ps[j]).sum()),int(((ps[0]==Y)&(ps[j]!=Y)).sum()),int(((ps[0]!=Y)&(ps[j]==Y)).sum()))
rng=np.random.default_rng(20261219)
draw=[]
for k in range(4000):
 a=rng.integers(0,len(Y)-13,size=(len(Y)+13)//14);ix=(a[:,None]+np.arange(14)[None,:]).ravel()[:len(Y)]
 val=ba(Y[ix],ps[0][ix]);draw.append([val-ba(Y[ix],p[ix]) for p in ps[1:]])
print("p05", (100*np.quantile(draw,.05,axis=0)).round(6).tolist())
