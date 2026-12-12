from pathlib import Path
from datetime import date
from decimal import Decimal as D
from collections import Counter
import json,sys,hashlib
def sign(x):return "+" if x>0 else "-" if x<0 else "0"
def state(cols):
    if any(not all(isinstance(v,(D,int)) for v in x) or list(x)!=sorted(x) for x in cols):
        return "missing"
    s="".join(sign(h+l-2*m) for l,m,h in cols)
    return s if "+" in s and "-" in s else "same_side"
upper=(98,100,106); lower=(94,100,102); neutral=(96,100,104)
assert state((upper,lower,neutral))=="+-0" and state((lower,upper,neutral))=="-+0"
assert {x[1] for x in (upper,lower,neutral)}=={100} and {x[2]-x[0] for x in (upper,lower,neutral)}=={8}
pins={"tgcr":"bfc15a68197f015de729ac3cfe690b008f07671a109143575a694b8157ec0fec",
      "bgcr":"39b8a64dd1ad1e916ef4042120e502bbc92770e9d2b982b25e86087977fca76a",
      "sofr":"64eb0df9bfbc1bcc7de5658ace99a9b96d418ca3477a98beed2dbeb6fca95205"}
data={}
for k,h in pins.items():
    raw=(Path(sys.argv[1])/(k+".json")).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    rows=json.loads(raw,parse_float=D)["refRates"]
    data[k]={r["effectiveDate"]:tuple(r[s] for s in ("percentPercentile1","percentRate","percentPercentile99")) for r in rows}
assert len({tuple(sorted(v)) for v in data.values()})==1
days=sorted(data["sofr"]); assert len(days)==938 and days[-1]=="2021-12-30"
out={}; open_=None; last=None
for d in days:
    y=d[:4]; acc=out.setdefault(y,Counter())
    gap=(date.fromisoformat(d)-date.fromisoformat(last)).days if last else 0
    x=state([data[k][d] for k in pins])
    acc["n"]+=1
    acc[x]+=1
    sig=x not in ("missing","same_side")
    if open_ is not None and (x!=open_ or gap>4):
        acc["closed"]+=1
        if sig and gap<=4:
            acc["switch"]+=1
            if sorted(x)==sorted(open_):acc["order_only"]+=1
        open_=None
    if open_ is None and sig:open_=x
    last=d
print(json.dumps(dict(year=out,last_open=open_),sort_keys=True))
