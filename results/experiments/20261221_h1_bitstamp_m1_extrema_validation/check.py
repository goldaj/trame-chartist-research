import hashlib,json,sys
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
r=Path(sys.argv[1])
expected={
  "trame-btc-h1-2018q4/hourly/2018-10.json": "afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025",
  "trame-btc-native-m1-20181001/am.json": "c8d63988727e186e3ecc417fc9fc773e4a6c25bdb1f0ed6f7cfdd2030d565c62",
  "trame-btc-native-m1-20181001/pm.json": "851b9ca5224e61fd932d3e86fe5fa5158397eba818b3a6f91a555f052b15949c",
  "trame-btc-native-m1-20181002-03/00.json": "d2923b2ec3f59c98c1e9e44fd22d83bf4eaa7cdfe73e8ec0b26035fb3c2146cf",
  "trame-btc-native-m1-20181002-03/01.json": "f28b78139e4644db4e3bc0a28568756e3511b102fec8cb73fd666f26958ee158",
  "trame-btc-native-m1-20181002-03/02.json": "facae6772f00367c3abafeb726446a0ecb5c2b22f073a4d121ec7f1d0e54e90c",
  "trame-btc-native-m1-20181002-03/03.json": "087a59ac3754d07641381ca0b379dce5c4f193b9159973727e42b3048dcbd31a",
  "trame-btc-native-m1-20181004-05/00.json": "dea1961e87ca2f4c4fd6598468e9091556877bcd2cb73b5a7f4ad9ce28e539c0",
  "trame-btc-native-m1-20181004-05/01.json": "eed70559527f4dc939c2266c1a0b1a6c33e16dabe913ce35f72bd5645045e311",
  "trame-btc-native-m1-20181004-05/02.json": "691e2855da85e79e523e7300fe72d7e3ca6520c80edfe1425a3475bf3a6a405c",
  "trame-btc-native-m1-20181004-05/03.json": "df769367281b46122ae26b21c65959fdc7b28ece1c10ef853f0ebe2f9afd3d4d"
}
def read(p):
 raw=(r/p).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==expected[p]
 data=json.loads(raw)["data"]
 assert data["pair"].upper().replace("/","")=="BTCUSD"
 out=[(int(x["timestamp"]),tuple(D(x[k]) for k in ("high","low","close","volume"))) for x in data["ohlc"]]
 assert all(l<=c<=h and v>=0 for _,(h,l,c,v) in out)
 return out
hourpath="trame-btc-h1-2018q4/hourly/2018-10.json"
m=sorted(x for p in expected if p!=hourpath for x in read(p))
h=dict(read(hourpath))
s=1538352000
assert [t for t,_ in m]==list(range(s,s+432000,60))
assert all(t in h for t in range(s,s+432000,3600))
n=Counter(hours=120,hours_with_zero=0,no_positive=0,high_damaged=0,low_damaged=0,
          high_only_zero=0,low_only_zero=0)
for i,t in enumerate(range(s,s+432000,3600)):
 b=[v for _,v in m[60*i:60*(i+1)]]
 pos=[v for v in b if v[3]>0]
 n["hours_with_zero"]+=len(pos)<60
 if not pos:
  n["no_positive"]+=1
  continue
 for k,key,fn in ((0,"high",max),(1,"low",min)):
  full=fn(v[k] for v in b)
  active=fn(v[k] for v in pos)
  close=fn(v[2] for v in b)
  target=h[t][k]
  n[key+"_only_zero"]+=not any(v[k]==full for v in pos)
  for mode,v in zip(("full","positive","close"),(full,active,close)):
   n[key+"_match_"+mode]+=v==target
  n[key+"_damaged"]+=full==target and active!=target
print(json.dumps(dict(counts=n,source_hashes=expected),sort_keys=True))
