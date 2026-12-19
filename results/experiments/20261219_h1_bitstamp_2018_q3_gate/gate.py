from decimal import Decimal
from pathlib import Path
import numpy as np
import hashlib,json,sys
def dt(s):return int(np.datetime64(s,"s").astype(int))
h=3600; bars={}; out={}
for m in (7,8,9):
    k=f"2018-{m:02}"
    x=(Path(sys.argv[1])/(k+".json")).read_bytes()
    data=json.loads(x)["data"]; assert data["pair"]=="BTC/USD"
    ts=[int(r["timestamp"]) for r in data["ohlc"]]
    grid=set(range(dt(k),dt(f"2018-{m+1:02}"),h))
    assert ts==sorted(set(ts)) and set(ts)<=grid
    for t,r in zip(ts,data["ohlc"]):
        o,hi,lo,c,v=[Decimal(str(r[z])) for z in ("open","high","low","close","volume")]
        assert all(z.is_finite() for z in (o,hi,lo,c,v))
        assert lo>0 and lo<=min(o,c)<=max(o,c)<=hi and v>=0 and t+h not in bars
        bars[t+h]=c
    out[k]={"bars":len(ts),"expected":len(grid),"sha256":hashlib.sha256(x).hexdigest(),
            "compared":0,"missing_label":0,"mismatch":0}
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
    t=z["t"];assert t.max()<dt("2022-01-01")
    bank={int(k):bool(y) for k,y in zip(t,z["y"]) if dt("2018-07")<k<=dt("2018-10")}
for t,c in bars.items():
    if t-h not in bars:continue
    k=str(np.datetime64(t-h,"s").astype("datetime64[M]"))
    dest=out[k]
    if t in bank:
        dest["compared"]+=1
        dest["mismatch"]+=int(bank[t]!=(c>bars[t-h]))
    else:dest["missing_label"]+=1
for d in out.values():
    d["coverage"]=d["bars"]/d["expected"]
    assert d["coverage"]>=.99 and d["mismatch"]==0 and d["missing_label"]==0
print(json.dumps({"input_bank_sha256":bh,"months":out},indent=2))
