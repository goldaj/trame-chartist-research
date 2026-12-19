from decimal import Decimal
from pathlib import Path
import numpy as np
import hashlib,json,sys
def dt(s):return int(np.datetime64(s,"s").astype(int))
h=3600; bars={}; out={}
s=(Path(sys.argv[3])/"2018-09.json").read_bytes()
assert hashlib.sha256(s).hexdigest()=="262158769c85b18d66631cd40c3226fcedb4cdf5e1033b967f79f3d542d4da77"
x=json.loads(s)["data"];assert x["pair"]=="BTC/USD"
last=x["ohlc"][-1]
br=dt("2018-10")
assert int(last["timestamp"])+h==br
bridge=Decimal(last["close"]);assert bridge.is_finite() and bridge>0
bars[br]=bridge
for m in (10,11,12):
    k=f"2018-{m:02}"
    x=(Path(sys.argv[1])/(k+".json")).read_bytes()
    data=json.loads(x)["data"]; assert data["pair"]=="BTC/USD"
    ts=[int(r["timestamp"]) for r in data["ohlc"]]
    grid=set(range(dt(k),(dt("2019-01") if m==12 else dt(f"2018-{m+1:02}")),h))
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
    bank={int(k):bool(y) for k,y in zip(t,z["y"]) if br<k<=dt("2019-01")}
assert br+h in bars and dt('2019-01') in bars and br+h in bank and dt('2019-01') in bank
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