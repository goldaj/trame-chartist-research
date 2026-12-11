from urllib.request import Request,urlopen
import json,sys,hashlib
from pathlib import Path
from datetime import datetime,timezone
from bisect import bisect_left
import numpy as np
from research.token_grammar import triscope as tr
PINS="53942c4de983ec30c3f543bf0021702a367b3d11b281a6d784a32b6e193142c1"
U="https://query1.finance.yahoo.com/v8/finance/chart/NVDA?period1=1483228800&period2=1640995200&interval=1d&events=split"
if len(sys.argv)>1:raw=Path(sys.argv[1]).read_bytes()
else:
 with urlopen(Request(U,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=10) as r:
  raw=r.read(1000001);assert r.geturl()==U and len(raw)<=1000000
assert hashlib.sha256(raw).hexdigest()==PINS
z=json.loads(raw)["chart"]["result"][0]
a=z["timestamp"];q=z["indicators"]["quote"][0];o,h,l,c=(q[k] for k in ("open","high","low","close"))
D=86400
times=[(t//D+1)*D+21600 for t in a]
def sign(x):return int(x>0)-int(x<0)
gaps=[0]+[sign(o[i]-c[i-1]) for i in range(1,len(a))]
d,ref=tr.hourly(Path("."),54);t,y,p,q=[d[k] for k in ("t","y","prior","cut")]
assert ref=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and len(t)==43800 and t.max()<tr.END
base=q>p
rows=[]
for j,cl in enumerate(t):
 now=int(cl)-3600;i=bisect_left(times,now)-1
 if i<2 or now-times[i]>=D:continue
 assert times[i]<now and (i+1==len(a) or now<=times[i+1])
 g=gaps[i];body=sign(c[i]-o[i]);c0=bool(base[j])
 e=g>0 and l[i]<o[i] or g<0 and h[i]>o[i]
 ce=g*body<0
 assert not ce or e
 arm=lambda p,gate:e and gate and p!=0 and (p>0) or (not(e and gate and p!=0) and c0)
 rows.append((j,e,ce,c0,arm(-g,True),arm(body,True),arm(-gaps[i-1],True),arm(-g,ce)))
idx,g,ce,b,*vals=map(np.asarray,zip(*rows));yrs=t[idx].astype("datetime64[s]").astype("datetime64[Y]").astype(str)
arms=dict(zip(("cut","bridge","body","delayed","close_gate"),[b,*vals]))
def stats(p,y,b):
 return {"ba":float(.5*(p[y].mean()+(~p[~y]).mean())),
 "fixes":int(((p==y)&(b!=y)).sum()),"harms":int(((p!=y)&(b==y)).sum())}
out={"pin":PINS,"gates":int(g.sum()),"close_gates":int(ce.sum()),"cohorts":{}}
for k,z in [(k,yrs==k) for k in np.unique(yrs)]+[("matched",np.ones(len(idx),bool))]:
 out["cohorts"][k]={"n":int(z.sum()),"scores":{k:stats(p[z],y[idx][z],b[z]) for k,p in arms.items()}}
out["cohorts"]["full"]={"n":len(t),"scores":{}}
for k,p in arms.items():
 zz=base.copy();zz[idx]=p;out["cohorts"]["full"]["scores"][k]=stats(zz,y,base)
print(json.dumps(out,indent=2))
