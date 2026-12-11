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

from research.token_grammar.wickchoir import read as btc_read
a,b=[read(k,sys.argv[i+1] if len(sys.argv)>i+1 else None) for i,k in enumerate(PINS)]
s=sorted(set(a)&set(b));a=np.log([a[k] for k in s]);b=np.log([b[k] for k in s])
D=86400;tms=[(d+1)*D+21600 for d in s]
arc,pin=tr.daily_record(Path("."),38)
t,y,p,q=[arc[k] for k in ("t","y","prior","additive")]
assert pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b" and len(t)==1826 and t.max()<tr.END
f=Path("input");assert hashlib.sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=btc_read("H1",f,3600)
x={int(t):float(v) for t,v in zip(ht,hx[:,3])}
btc={k//D:np.log(v) for k,v in x.items() if k%D==0 and all(k-j*3600 in x for j in range(24))}
assert all(bool(v)==(btc[t0//D]>btc[t0//D-1]) for t0,v in zip(t,y))
base=q>p
def rank(btc,*stocks):
 if btc in stocks or stocks[0]==stocks[1]:return 0
 return int(btc>max(stocks))-int(btc<min(stocks))
def res(k,c,j):
 return rank(c,a[k]-a[k-j],b[k]-b[k-j])
rows=[]
for i,t0 in enumerate(t):
 o=int(t0)-D;k=bisect_left(tms,o)-1
 if k<10 or o-tms[k]>=2*D or any(s[k-j] not in btc for j in (0,1,5)):continue
 assert tms[k]<o and s[k]*D<o
 c1,c5=[btc[s[k]]-btc[s[k-j]] for j in (1,5)]
 r1,r5=res(k,c1,1),res(k,c5,5)
 l1,l5=res(k-5,c1,1),res(k-5,c5,5)
 gate=r1*r5==-1;lg=l1*l5==-1
 bo=bool(base[i])
 rows.append((i,gate,lg,bo,r1<0 if gate else bo,c1<0 if gate and c1!=0 else bo,l1<0 if lg else bo))
idx,g,lg,bo,*vs=map(np.asarray,zip(*rows))
yr=t[idx].astype("datetime64[s]").astype("datetime64[Y]").astype(str)
arms=dict(zip(("twin","rank_rotation","anti_btc","lag_equities"),[bo,*vs]))
def stat(p,y,b):
 return {"ba":float(.5*(p[y].mean()+(~p[~y]).mean())),
 "fixes":int(((p==y)&(b!=y)).sum()),"harms":int(((p!=y)&(b==y)).sum())}
out={"source_pins":PINS,"cohorts":{}}
for k,z in [(k,yr==k) for k in np.unique(yr)]+[("matched",np.ones(len(idx),bool))]:
 out["cohorts"][k]={"n":int(z.sum()),"gates":int(g[z].sum()),"lag_gates":int(lg[z].sum()),"arms":{f:stat(v[z],y[idx][z],bo[z]) for f,v in arms.items()}}
out["cohorts"]["full"]={"n":len(t),"arms":{}}
for k,v in arms.items():
 zz=base.copy();zz[idx]=v;out["cohorts"]["full"]["arms"][k]=stat(zz,y,base)
print(json.dumps(out,indent=2))
