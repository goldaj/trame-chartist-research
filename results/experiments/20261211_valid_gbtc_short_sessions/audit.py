from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np,json,hashlib,sys
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
SHORT={'2019-07-03','2019-11-29','2019-12-24','2020-11-27','2020-12-24','2021-11-26'}
ny=ZoneInfo("America/New_York")
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="b7411e0c43cb8bc9173e58402c2377f32d2bcffd98be35e87167d00370d02fd8"
q=json.loads(raw)["chart"]["result"][0]
v=[(datetime.fromtimestamp(t,ny).date().isoformat(),x) for t,x in zip(q["timestamp"],q["indicators"]["quote"][0]["close"])]
assert len(v)==757 and all(d<"2022-01-01" for d,x in v)
assert SHORT.issubset({d for d,x in v})
p=Path("input");assert hashlib.sha256(tr.files(p,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=read("H1",p,3600)
x={int(t):float(c) for t,c in zip(ht,hx[:,3])}
clock=lambda d,h:int(datetime.fromisoformat(d).replace(hour=h,tzinfo=ny).timestamp())
def btc(d,h):return x[clock(d,h)]
pairs=[(a,b) for a,b in zip(v,v[1:]) if any(d in SHORT for d,z in (a,b))]
gaps=0;diff=[]; signs=0
for (a,p),(b,q) in pairs:
    v0=q/p/(btc(b,16)/btc(a,16))-1
    v1=q/p/(btc(b,13 if b in SHORT else 16)/btc(a,13 if a in SHORT else 16))-1
    signs+=np.sign(v0)!=np.sign(v1)
    diff.append(abs(v0-v1))
print(json.dumps(dict(guard_days=len(SHORT),pairs=len(pairs),sign_changes=int(signs),mean_abs_pp=float(100*np.mean(diff)),max_abs_pp=float(100*max(diff)))))
