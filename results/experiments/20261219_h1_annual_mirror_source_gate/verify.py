"""Validate pinned annual archives; no raw observations in output."""
import csv, gzip, hashlib, json, sys
from pathlib import Path
from datetime import datetime, timezone
from decimal import Decimal
EXPECTED = {
 2017:(8310425,"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e","260c4e35a6c14e9bcfd67e62d45ce4bc0d613d63"),
 2018:(9354174,"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","3da97ba750c6cd171dc65e9824ef472473f220dc"),
}
def dt(s):
 t=datetime.fromisoformat(s.replace("Z","+00:00"))
 if t.tzinfo is None:t=t.replace(tzinfo=timezone.utc) # datetime_utc schema
 if t.utcoffset().total_seconds()!=0 or t.second or t.microsecond:raise ValueError("not UTC minute grid")
 return int(t.timestamp())
def fixture():
 assert dt("2018-01-01 01:00")==dt("2018-01-01T01:00:00Z")
 for bad in ("2018-01-01 01:00:01","2018-01-01 01:00:00+01:00"):
  try:dt(bad)
  except ValueError:pass
  else:raise ValueError("bad timestamp accepted")
 print("three timestamp checks passed")
def verify(path,yr):
 p=Path(path);raw=p.read_bytes()
 sha=hashlib.sha256(raw).hexdigest(); blob=hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
 assert (len(raw),sha,blob)==EXPECTED[yr],"archive mismatch"
 start=dt(f"{yr}-01-01");end=dt(f"{yr+1}-01-01")
 prev=start-60; bars={}; rows=zeros=internal_gaps=0
 with gzip.open(p,"rt",encoding="utf-8-sig",newline="") as g:
  reader=csv.DictReader(g)
  assert {"datetime_utc","open","high","low","close","volume"}.issubset(reader.fieldnames)
  for row in reader:
   t=dt(row["datetime_utc"])
   assert start<=t<end and prev<t
   internal_gaps+=(t-prev)//60-1;prev=t
   o,h,l,c,v=[Decimal(row[k]) for k in ("open","high","low","close","volume")]
   assert all(x.is_finite() for x in (o,h,l,c,v)) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
   rows+=1;zeros+=v==0
   if t%3600==3540:bars[t+60]=c
 info={"rows":rows,"grid_missing":internal_gaps+(end-prev)//60-1,"zero_volume":zeros,
       "sha256":sha,"git_blob_sha1":blob}
 return bars,info
if sys.argv[1]=="--fixture":
 fixture()
else:
 _,a=verify(sys.argv[1],2017); b,details=verify(sys.argv[2],2018)
 nat={}
 for m in range(1,7):
  p=Path(sys.argv[3])/f"2018-{m:02}.json"
  data=json.loads(p.read_bytes())["data"];assert data["pair"]=="BTC/USD"
  for e in data["ohlc"]:nat[int(e["timestamp"])+3600]=Decimal(e["close"])
 both=sorted(set(nat)&set(b)); pair=[t for t in both if t-3600 in nat and t-3600 in b]
 print(json.dumps({"2017":a,"2018":details,"native":len(nat),"paired_closes":len(both),
 "exact_closes":sum(nat[t]==b[t] for t in both),"paired_signs":len(pair),
 "exact_signs":sum((nat[t]>nat[t-3600])==(b[t]>b[t-3600]) for t in pair)},indent=2))
