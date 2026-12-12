import csv, json, hashlib, sys
from pathlib import Path
from datetime import datetime
from decimal import Decimal
def rate(row,method,tenor):
    return int(100*Decimal(row[f"real_{method}_cmt_{tenor}yr"]))
def sign(x):
    return (x>0)-(x<0)
raw=Path(sys.argv[1]).read_bytes()
rows=list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))
dates=[datetime.strptime(r["date"],"%m/%d/%Y").date() for r in rows]
assert dates==sorted(set(dates))
assert str(dates[0])=="2020-10-01" and str(dates[-1])=="2021-09-30"
def build(m):
    levels=[rate(r,m,10) for r in rows]
    return {"level_sign":[sign(x) for x in levels],
        "move1_sign":[sign(b-a) for a,b in zip(levels,levels[1:])],
        "move5_sign":[sign(b-a) for a,b in zip(levels,levels[5:])],
        "slope5_10_sign":[sign(rate(r,m,10)-rate(r,m,5)) for r in rows],
        "slope10_30_sign":[sign(rate(r,m,30)-rate(r,m,10)) for r in rows]}
a,b=build("hs"),build("mc")
print(json.dumps({"sha256":hashlib.sha256(raw).hexdigest(),
    "signs":{k:{"n":len(a[k]),"changed":sum(x!=y for x,y in zip(a[k],b[k])),
    "opposite":sum(x*y==-1 for x,y in zip(a[k],b[k]))} for k in a}},indent=2))
