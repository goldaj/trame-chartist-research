from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from decimal import Decimal
from collections import Counter
import csv,io,sys,json,hashlib,itertools
gold=Path(sys.argv[1])
brent=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(brent).hexdigest()=="71c5209eb0e8c07383aa882fd40346f8100ba6379f24786cf29158872e8679fe"
spot_g={d:Decimal(str(v)) for d,v in json.loads(gold.read_text())}
spot_b={r["observation_date"]:Decimal(r["DCOILBRENTEU"]) for r in csv.DictReader(io.StringIO(brent.decode("utf-8-sig"))) if r["DCOILBRENTEU"] not in ("",".")}
def read(name,sha):
 b=(Path(sys.argv[3])/f"{name}.json").read_bytes()
 assert hashlib.sha256(b).hexdigest()==sha
 q=json.loads(b)["chart"]["result"][0];tz=ZoneInfo(q["meta"]["exchangeTimezoneName"])
 v=q["indicators"]["quote"][0];x={}
 for t,o,h,l,c in zip(q["timestamp"],*(v[k] for k in ("open","high","low","close")),strict=True):
  if None in (o,h,l,c) or not 0<l<=min(o,c)<=max(o,c)<=h:continue
  x[datetime.fromtimestamp(t,tz).date().isoformat()]=Decimal(str(c))
 return x
fg=read("GC=F","2a9942fd2f11748cc56002a9e85374f93cb30a2b000954d8b8bed8e47c73239c")
fb=read("BZ=F","fafcfc31f8cf09d77f9d7d418aa4662621c24b692392a9ae6a1d61cf9a7c697f")
spx=read("^GSPC","40ace77e263699f096531e25f5dac59f6449764bd0683adf03c0772423fd3034")
def pairs(p):
 assert all("2017-01-01"<=d<"2022-01-01" and v>0 for d,v in p.items())
 s=sorted(p);return set(zip(s,s[1:]))
p=sorted(set.intersection(*(pairs(x) for x in (spot_g,spot_b,fg,fb,spx))))

def winners(a,b):
 vals=[[mp[b]/mp[a] for mp in group] for group in ((spot_g,fg),(spot_b,fb),(spx,))]
 return [v.index(max(v)) if v.count(max(v))==1 else None for v in itertools.product(*vals)]

from bisect import bisect_left
import numpy as np
from research.token_grammar import triscope as tr
D=86400; times=[];rob=[];spot=[]
for (a,b),(b2,c) in zip(p,p[1:]):
 if b!=b2:continue
 aa,bb=winners(a,b),winners(b,c)
 q=[x!=y for x,y in zip(aa,bb)]
 robust=2 if None in aa+bb else (1 if all(q) else 0 if not any(q) else 2)
 times.append(int(np.datetime64(c,"s").astype(int))+8*D+21600)
 rob.append(robust);spot.append(int(q[0]) if aa[0] is not None and bb[0] is not None else 2)
assert len(times)==1114
arc,pin=tr.daily_record(Path("."),38);t,y,p,q=[arc[k] for k in ("t","y","prior","additive")]
assert pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b" and len(t)==1826 and t.max()<tr.END
from research.token_grammar.wickchoir import read as btc_read
bf=Path("input");assert hashlib.sha256(tr.files(bf,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=btc_read("H1",bf,3600)
x={int(v):float(p0) for v,p0 in zip(ht,hx[:,3])}
days={k//D:v for k,v in x.items() if k%D==0 and all(k-j*3600 in x for j in range(24))}
assert all(bool(v)==(days[t0//D]>days[t0//D-1]) for t0,v in zip(t,y))
base=q>p
rows=[]
for i,t0 in enumerate(t):
 o=int(t0)-D; a=bisect_left(times,o)-1; b=bisect_left(times,o-7*D)-1
 if min(a,b)<0 or not (o-times[a]<2*D and o-times[b]-7*D<2*D):continue
 assert times[a]<o and times[b]+7*D<o
 rows.append((i,a,b,rob[a],rob[b],spot[a]))
idx,day,lagday,f,h,j=map(np.asarray,zip(*rows))
split=1546300800
trn=t[idx]<split-D
test=t[idx]-D>=split
active=base[idx].astype(int)
def fit(tags,days,target):
 keys=list(zip(active,tags));w={}
 for x in np.flatnonzero(trn):
  v=w.setdefault(keys[x],[0.,0,set()])
  v[0]+=int(target[x])-q[idx[x]];v[1]+=1;v[2].add(int(days[x]))
 w={k:v[0]/(30+v[1]) for k,v in w.items() if v[1]>=20 and len(v[2])>=12}
 return np.clip(q[idx]+np.asarray([w.get(k,0.) for k in keys]),0,1),len(w)
allarms={"twin":q[idx]};cells={}
for k,m,d in [("only_twin",np.zeros(len(idx),int),day),("robust",f,day),("all_spot",j,day),("late",h,lagday)]:
 pred,cells[k]=fit(m,d,y[idx]); yy=y[idx].copy();yy[test]=~yy[test]
 assert np.array_equal(pred,fit(m,d,yy)[0])
 allarms[k]=pred
def metrics(prob,y,prior,base):
 p=prob>prior
 return dict(ba=float(.5*(p[y].mean()+(~p[~y]).mean())),brier=float(np.mean((prob-y)**2)),
 fixes=int(((p==y)&(base!=y)).sum()),harms=int(((p!=y)&(base==y)).sum()))
yr=t[idx].astype("datetime64[s]").astype("datetime64[Y]").astype(str)
out={"train_n":int(trn.sum()),"cells":cells,"monitor_tokens":dict(Counter(map(int,f[test]))),"cohorts":{}}
for k,z in [(k,test&(yr==k)) for k in ("2019","2020","2021")]+[("matched",test)]:
 x=idx[z]
 out["cohorts"][k]={"n":len(x),"source_changes":int(len(set(day[z]))),"arms":{f:metrics(v[z],y[x],p[x],base[x]) for f,v in allarms.items()}}
zf=t-D>=split;out["cohorts"]["full"]={"n":int(zf.sum()),"arms":{}}
for k,v in allarms.items():
 a=q.copy();a[idx[test]]=v[test];out["cohorts"]["full"]["arms"][k]=metrics(a[zf],y[zf],p[zf],base[zf])
print(json.dumps(out,indent=2))