from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys
pins={"2017-01-01":"de3efef2369906a2442e34ec43ea831e045fc4c10f19afef8a9a0e25acb92beb",
      "2020-01-01":"f74711326c516ee07d1c67b7872dbb6540c7d0b39a4250283ebd6499d7561ff1",
      "2021-01-01":"74236df49c32b89ab5ed668e0e1640e683a59732f4b63961f0d9766c737e177b"}

def sign(x):return (x>0)-(x<0)
def cmp(a,b):return sign(a[0]*b[1]-a[1]*b[0])
def factors(x):
    ti,to,ai,ao=x
    assert min(x)>0 and ai<=ti and ao<=to
    return (ti,to),(ai*to,ao*ti),(ai,ao)
def letter(u,v):
    a,b,c=(cmp(y,x) for x,y in zip(factors(u),factors(v)))
    if a*b>=0:return "joint"
    if c==0:return "balance"
    return "T" if c==a else "F"
base=(6,6,3,3); demand=(9,3,4,2); fill=(5,7,4,2)
assert (letter(base,demand),letter(base,fill))==("T","F")
assert sum(demand[:2])==sum(fill[:2]) and demand[2:]==fill[2:]
rows=[]
for k,h in pins.items():
    raw=(Path(sys.argv[1])/(k+".json")).read_bytes();assert sha256(raw).hexdigest()==h
    rows.extend(json.loads(raw)["data"])
rows.sort(key=lambda r:r["auction_date"]);assert len(rows)==len({r["auction_date"] for r in rows})==261
c=Counter(); years={}
prev=None; opened=None
for r in rows:
    a,ti,ai,t=[int(r[k]) for k in ("comp_accepted","indirect_bidder_tendered","indirect_bidder_accepted","comp_tendered")]
    current=ti,t-ti,ai,a-ai
    if prev is None:prev=current;continue
    sym=letter(prev,current); prev=current
    c[sym]+=1
    stats=years.setdefault(r["auction_date"][:4],Counter()); stats[sym]+=1
    if opened and sym!=opened:
        c["closed"]+=1
        stats["switch" if sym in ("T","F") else "outside"]+=1
        c["switch" if sym in ("T","F") else "outside"]+=1
        opened=None
    if opened is None and sym in ("T","F"):opened=sym
print(json.dumps(dict(total=c,years=years,opened=opened),sort_keys=True))
