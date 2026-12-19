from decimal import Decimal
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
D=86400
def utc(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
out={}
def load(tag,p,start,end):
    b=Path(p).read_bytes(); sha=hashlib.sha256(b).hexdigest()
    a=json.loads(b)["data"];assert a["pair"]=="BTC/USD"
    assert [int(r["timestamp"]) for r in a["ohlc"]]==list(range(utc(start),utc(end),D))
    res={}
    for r in a["ohlc"]:
        q=tuple(Decimal(str(r[z])) for z in ("open","high","low","close","volume"));o,h,l,c,v=q
        assert all(z.is_finite() for z in q) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
        res[int(r["timestamp"])]=q
    out[tag]={"sha256":sha,"bars":len(res)}
    return res
P={}
for y in (2013,2014):
    P.update(load(str(y),f"{y}.json",f"{y}-01-01",f"{y+1}-01-01"))
Q=load("2015_previous",sys.argv[1],"2015-01-01","2016-01-01")
assert out["2015_previous"]["sha256"]=="91f1ded43a6fe8be93b7615ae505ab3e9f7d5d26c06578bab97131d970bc79a2"
A=P|Q
B=load("bridge","bridge.json","2014-12-31","2015-01-02")
match=sum(sum(v==w for v,w in zip(A[t],r)) for t,r in B.items())
t,u=sorted(B)
assert match==10 and (A[u][3]>A[t][3])==(B[u][3]>B[t][3])
assert list(P)==list(range(utc("2013-01-01"),utc("2015-01-01"),D))
print(json.dumps({"files":out,"earlier_new_bars":len(P),"matched_bridge_fields":match,"bridge_labels_consistent_at_same_source":1},indent=2))
