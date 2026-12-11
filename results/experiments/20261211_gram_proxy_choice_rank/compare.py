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
out=Counter();w=Counter()
for a,b in p:
 legs=[[mp[b]/mp[a] for mp in group] for group in ((spot_g,fg),(spot_b,fb),(spx,))]
 grid=list(itertools.product(*legs))
 ranks=[tuple(sorted(range(3),key=lambda j:v[j],reverse=True)) if len(set(v))==3 else None for v in grid]
 tops=[v.index(max(v)) if v.count(max(v))==1 else None for v in grid]
 lo=[min(x) for x in legs];hi=[max(x) for x in legs]
 ids=[j for j in range(3) if all(lo[j]>hi[k] for k in range(3) if k!=j)]
 top_ok=all(k==tops[0] for k in tops) and tops[0] is not None
 full_ok=all(k==ranks[0] for k in ranks) and ranks[0] is not None
 assert ids==([tops[0]] if top_ok else [])
 if ranks[0] is not None:
  i,j,k=ranks[0];assert full_ok==(lo[i]>hi[j] and lo[j]>hi[k])
 out["n"]+=1;out["certified_winner"]+=int(top_ok);out["certified_full_rank"]+=int(full_ok)
 out["two_extreme_arms_different_winner"]+=int(tops[0]!=tops[-1])
 out["mixed_arms_break_extreme_winner_agreement"]+=int(tops[0]==tops[-1] and tops[0] is not None and not top_ok)
 if top_ok:w[("gold","brent","spx")[tops[0]]]+=1
print(json.dumps(dict(metrics=out,certified_by_asset=w),indent=2))
