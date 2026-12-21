import hashlib,json,sys
from datetime import datetime,timezone
from decimal import Decimal as D
from pathlib import Path
root=Path(sys.argv[1])
def read(p):
 raw=p.read_bytes()
 data=json.loads(raw)["data"]
 assert data["pair"].upper().replace("/","")=="BTCUSD"
 rows=[(int(x["timestamp"]),tuple(D(x[k]) for k in ("open","high","low","close","volume"))) for x in data["ohlc"]]
 assert all(l<=min(o,c)<=max(o,c)<=h and v>=0 for _,(o,h,l,c,v) in rows)
 return rows,hashlib.sha256(raw).hexdigest()
hour,hs=read(root/"trame-btc-h1-2018q4/hourly/2018-10.json")
assert hs=="afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025"
h=dict(hour)
assert len(h)==744
def sign(x):return (x>0)-(x<0)
out={}
for day in (8,22,29):
 s=int(datetime(2018,10,day,tzinfo=timezone.utc).timestamp())
 rows,sha=read(root/f"m1-october-mondays/{day:02d}.json")
 grid=list(range(s,s+57600,60))
 assert [t for t,q in rows]==grid
 assert [t for t,q in rows[:11]+rows[12:]]!=grid
 t0=list(range(s,s+57600,3600))
 n=[0]*6
 mc=[]; hc=[]
 for i,t in enumerate(t0):
  b=[q for _,q in rows[i*60:(i+1)*60]]
  o,H,l,c,v=h[t]
  vals=[b[0][0], next((z[0] for z in b if z[-1]>0),None),
        max(z[1] for z in b),min(z[2] for z in b),b[-1][3],sum(z[-1] for z in b)]
  n=[k+int(x==y) for k,x,y in zip(n,vals,[o,o,H,l,c,v])]
  mc.append(vals[4]);hc.append(c)
 a=[sign(y-x) for x,y in zip(mc,mc[1:])]
 ref=[sign(y-x) for x,y in zip(hc,hc[1:])]
 out[str(day)]=dict(sha256=sha,minutes=len(rows),hours=len(t0),counts=dict(zip(
         ("first_open","trade_open","high","low","close","volume"),n)),
         sign_same=sum(x==y for x,y in zip(a,ref)),sign_total=15,
         lag_same=sum(x==y for x,y in zip(a[1:],ref[:-1])),lag_total=14)
print(json.dumps(dict(hour_sha256=hs,days=out),sort_keys=True))
