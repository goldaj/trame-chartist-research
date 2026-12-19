from decimal import Decimal
from pathlib import Path
import numpy as np, json, hashlib, sys
def dt(s):return int(np.datetime64(s,"s").astype(int))
h=86400; bars={}; out={}
for year,folder in [(2015,sys.argv[1]),(2016,sys.argv[1]),(2017,sys.argv[2])]:
    b=(Path(folder)/(str(year)+".json")).read_bytes()
    d=json.loads(b)["data"]; assert d["pair"]=="BTC/USD"
    grid=list(range(dt(str(year)),dt(str(year+1)),h))
    x=[r for r in d["ohlc"] if grid[0]<=int(r["timestamp"])<=grid[-1]]
    assert [int(r["timestamp"]) for r in x]==grid
    for r in x:
        o,a,b0,c,v=[Decimal(str(r[z])) for z in ("open","high","low","close","volume")]
        assert all(z.is_finite() for z in (o,a,b0,c,v)) and 0<b0<=min(o,c)<=max(o,c)<=a and v>=0
        t=int(r["timestamp"])+h
        assert t not in bars; bars[t]=c
    out[year]={"days":len(grid),"outside_rows_not_consumed":len(d["ohlc"])-len(x),"sha256":hashlib.sha256(b).hexdigest()}
with np.load(sys.argv[3],allow_pickle=False) as z:
    dig=hashlib.sha256()
    for k in z.files:
        dig.update(k.encode());dig.update(z[k].tobytes())
    assert dig.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
    assert z["t"].max()<dt("2022")
    old={int(t):bool(y) for t,y in zip(z["t"],z["y"]) if dt("2017")<t<=dt("2018")}
native={t:bars[t]>bars[t-h] for t in bars if dt("2017")<t<=dt("2018")}
assert len(native)==365
mis=sum(native[t]!=y for t,y in old.items())
t=dt("2017-01-02")
assert len(old)>0 and mis==0
print(json.dumps({"years":out,"old_daily_bank_logical_hash":dig.hexdigest(),"labels_compared_2017":len(old),
                  "labels_native_2017":len(native),"labels_not_in_bank_2017":len(native)-len(old),
                  "bridge_target_label_in_bank":t in old,"mismatches":mis},indent=2))
