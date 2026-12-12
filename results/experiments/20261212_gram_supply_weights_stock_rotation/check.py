from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
from datetime import datetime
import json,sys
def sign(x):return (x>0)-(x<0)
def token(p,q):
    d0=q[0]-p[0];d1=q[1]-p[1]
    return (sign(d0+d1),sign(d0*p[1]-d1*p[0]),sign(d0*p[1]+d1*p[0]),d0/p[0]+d1/p[1])
p=(D(100),D(200)); qa=(D(104),D(200)); qb=(D(101),D(206))
x=token(p,qa);y=token(p,qb)
assert x[0]==y[0]==1 and x[3]==y[3] and x[1]==-y[1]
pins={"2020-03-09":"9d5ec0ea72dc630f06b8b5f5cffee98c76f85745cf8249264c63f48ae0faba29",
      "2021-12-13":"08bf3e96ace91296af4f2dedfdb20378e16d16be5ceeaf38f174caac5de75f85"}
for k,h in pins.items():
    raw=(Path(sys.argv[1])/(k+".json")).read_bytes(); assert sha256(raw).hexdigest()==h
    rows=json.loads(raw)["data"]; assert len(rows)==16
    data={c:{r["time"]:D(r["SplyCur"]) for r in rows if r["asset"]==c} for c in ("usdc","usdt")}
    days=sorted(data["usdc"].keys()&data["usdt"].keys())
    looks=[tuple(data[c][s] for c in ("usdc","usdt")) for s in days]
    assert len(looks)==8
    for a,b in zip(days,days[1:]):assert (datetime.fromisoformat(b[:-1])-datetime.fromisoformat(a[:-1])).days==1
    t=[token(p,q) for p,q in zip(looks,looks[1:])]
    a=None; switched=0
    for i,(net,share,mean,_) in enumerate(t):
        if not net or not share: a=None;continue
        if a is None or a[1]!=net or i-a[0]>3: a=(i,net,share);continue
        if a[2]!=share:switched+=1;a=(i,net,share)
    print(json.dumps(dict(window=k,n=len(t),switched=switched,mean_weighted_conflicts=sum(a!=c for a,b,c,d in t),
                          total_share_diff=sum(a!=b for a,b,c,d in t))))
