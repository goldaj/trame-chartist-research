from urllib.request import Request,urlopen
import json,sys,hashlib
from pathlib import Path
from datetime import datetime,timezone
from bisect import bisect_left
import numpy as np
from research.token_grammar import triscope as tr
PINS={"NVDA":"53942c4de983ec30c3f543bf0021702a367b3d11b281a6d784a32b6e193142c1","%5EGSPC":"40ace77e263699f096531e25f5dac59f6449764bd0683adf03c0772423fd3034"}
def read(k,path):
 if path and Path(path).exists():raw=Path(path).read_bytes()
 else:
  u=f"https://query1.finance.yahoo.com/v8/finance/chart/{k}?period1=1483228800&period2=1640995200&interval=1d"+("&events=split" if k=="NVDA" else "")
  with urlopen(Request(u,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=10) as r:
   raw=r.read(1000001);assert r.geturl()==u and len(raw)<=1000000
 assert hashlib.sha256(raw).hexdigest()==PINS[k]
 z=json.loads(raw)["chart"]["result"][0]
 return {int(t)//86400:float(p) for t,p in zip(z["timestamp"],z["indicators"]["quote"][0]["close"])}
a,b=[read(k,sys.argv[i+1] if len(sys.argv)>i+1 else None) for i,k in enumerate(PINS)]
s=sorted(set(a)&set(b)); a=np.log([a[k] for k in s]);b=np.log([b[k] for k in s]);ds=np.sign(np.diff(b)); rel=np.sign(np.diff(a)-np.diff(b))
tms=[(d+1)*86400+21600 for d in s[1:]]
arch,ref=tr.hourly(Path("."),54);t,y,p,q=[arch[k] for k in ("t","y","prior","cut")]
assert ref=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and len(t)==43800 and t.max()<tr.END
base=q>p;entry=[]
for i,t0 in enumerate(t):
 o=int(t0)-3600; k=bisect_left(tms,o)-1
 if k>=5 and o-tms[k]<86400:
  assert tms[k]<o and tms[k-5]<o
  entry.append((i,k))
idx,j=map(np.asarray,zip(*entry))
border=1546300800
trn=t[idx]<border-86400
test=t[idx]-3600>=border
bias=abs(q[idx]-p[idx]); threshold=float(np.median(bias[trn]))
ctl=(base[idx].astype(int),bias>threshold);ys=y[idx]
def fit(features,labels):
 prior=float(labels[trn].mean());names=tuple(zip(*features));groups={}
 for r in np.flatnonzero(trn):
  k=names[r]
  if k not in groups:groups[k]=[0,0,set()]
  x=groups[k];x[0]+=int(labels[r]);x[1]+=1;x[2].add(int(j[r]))
 good={k:(up+20*prior)/(n+20)>prior for k,(up,n,days) in groups.items() if n>=100 and len(days)>=12}
 return np.array([good.get(k,bool(base[i])) for k,i in zip(names,idx)]),len(good)
arms={"cut":base[idx]}
ng={}
for key,f in {"calibrator":ctl,"spx":(*ctl,ds[j]),"context":(*ctl,ds[j],rel[j]),"delayed":(*ctl,ds[j],rel[j-5])}.items():
 v,k=fit(f,ys); changed=ys.copy();changed[test]=~changed[test]
 assert np.array_equal(v,fit(f,changed)[0])
 arms[key]=v;ng[key]=k
def stat(p,y,b):
 return {"ba":float(.5*(p[y].mean()+(~p[~y]).mean())),
 "fixes":int(((p==y)&(b!=y)).sum()),"harms":int(((p!=y)&(b==y)).sum())}
yr=t[idx].astype("datetime64[s]").astype("datetime64[Y]").astype(str)
out={"train_n":int(trn.sum()),"active_train_cells":ng,"source_pins":PINS,"cohorts":{}}
for k,z in [(k,test&(yr==k)) for k in ("2019","2020","2021")]+[("matched",test)]:
 out["cohorts"][k]={"n":int(z.sum()),"unique_session_n":int(len(np.unique(j[z]))),"arms":{f:stat(v[z],ys[z],base[idx][z]) for f,v in arms.items()}}
zf=t-3600>=border
out["cohorts"]["full"]={"n":int(zf.sum()),"arms":{}}
for k,v in arms.items():
 zz=base.copy();zz[idx[test]]=v[test];out["cohorts"]["full"]["arms"][k]=stat(zz[zf],y[zf],base[zf])
print(json.dumps(out,indent=2))
