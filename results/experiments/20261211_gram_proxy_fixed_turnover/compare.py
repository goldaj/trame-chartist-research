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
out=Counter()
for (a,b),(b2,c) in zip(p,p[1:]):
 if b!=b2:continue
 out["n"]+=1
 lhs,rhs=winners(a,b),winners(b,c)
 if None in lhs or None in rhs:
  out["ties"]+=1;continue
 same=[x!=y for x,y in zip(lhs,rhs)]
 fixed=all(same);variable=all(x!=y for x in lhs for y in rhs)
 named=len(set(lhs))==len(set(rhs))==1 and lhs[0]!=rhs[0]
 if variable:assert fixed
 if named:assert variable
 out["fixed_change"]+=int(fixed)
 out["independent_proxy_change"]+=int(variable)
 out["named_change"]+=int(named)
 out["fixed_no_change"]+=int(not any(same))
 out["uncertain_fixed"]+=int(any(same) and not fixed)
 out["both_homogeneous_arms_disagree_with_mixed"]+=int(same[0] and same[-1] and not fixed)
assert out["n"]==out["fixed_change"]+out["uncertain_fixed"]+out["fixed_no_change"]+out["ties"]
print(json.dumps(out,indent=2))
