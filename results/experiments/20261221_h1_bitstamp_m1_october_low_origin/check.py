import hashlib,json,sys
from collections import Counter
from datetime import datetime,timezone
from decimal import Decimal as D
from pathlib import Path
r=Path(sys.argv[1])
expected={
 "trame-btc-h1-2018q4/hourly/2018-10.json":"afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025",
 "m1-october-mondays/08.json":"0bfaff9dfe1c561163d1402f625c0785acb26c47f4f88814bda6fca0d93504dc",
 "m1-october-mondays/22.json":"1fc46c5c5c85ce318c521f180d1fcd52c2ae2aa081167e5fa95914f30172a93b",
 "m1-october-mondays/29.json":"d3f5b11415b0ef5463788da1f960daaf156143377c56bd161226319b803fd8c7"}
def read(p):
 raw=(r/p).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==expected[p]
 data=json.loads(raw)["data"]
 assert data["pair"].upper().replace("/","")=="BTCUSD"
 out=[(int(x["timestamp"]),tuple(D(x[k]) for k in ("high","low","close","volume"))) for x in data["ohlc"]]
 assert all(l<=c<=h and v>=0 for _,(h,l,c,v) in out)
 return out
h=dict(read(next(iter(expected))))
n=Counter()
anomalies=[]
for day in (8,22,29):
 s=int(datetime(2018,10,day,tzinfo=timezone.utc).timestamp())
 xs=read(f"m1-october-mondays/{day:02d}.json")
 assert [t for t,_ in xs]==list(range(s,s+57600,60))
 for i,t in enumerate(range(s,s+57600,3600)):
  b=[v for _,v in xs[60*i:60*(i+1)]]
  pos=[v for v in b if v[3]>0]
  assert pos
  for k,key,fn in ((0,"high",max),(1,"low",min)):
   full=fn(v[k] for v in b)
   active=fn(v[k] for v in pos)
   close=fn(v[2] for v in b)
   target=h[t][k]
   owners={v[3]>0 for v in b if v[k]==full}
   loc="mixed" if len(owners)==2 else ("positive" if True in owners else "zero")
   flags=[full==target,active==target,close==target]
   n[key+"_owner_"+loc]+=1
   for mode,ok in zip(("full","positive","close"),flags):
    n[key+"_match_"+mode]+=ok
   if flags[0] and not flags[1]:n[key+"_damaged"]+=1
   if not flags[0]:
    anomalies.append(dict(utc=datetime.fromtimestamp(t,timezone.utc).isoformat(),
                          field=key,owner=loc,full_matches=flags[0],
                          positive_matches=flags[1],close_matches=flags[2],
                          positive_minutes=len(pos),low_full_below_native=full<target if k==1 else None))
print(json.dumps(dict(counts=n,anomalies=anomalies),sort_keys=True))
