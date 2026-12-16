import datetime as d, json, hashlib, sys, bisect
from collections import Counter
from pathlib import Path
from zoneinfo import ZoneInfo
p=Path(sys.argv[1])
r=p.read_bytes()
assert hashlib.sha256(r).hexdigest()=="ee67327bb7197773637a3c324748854722ef7f03377febc7738e06cd7d51aaa1"
rows=sorted((z for z in json.loads(r)["repo"]["operations"]
 if (z["operationType"],z["term"],z["auctionStatus"],z["closeTime"])==("Reverse Repo","Overnight","Results","13:15")
 and any(x["securityType"]=="Treasury" for x in z["details"])),key=lambda z:z["operationDate"])
dt=d.date.fromisoformat 
days=[dt(z["operationDate"]) for z in rows]
nextutc=[d.datetime.combine(s+d.timedelta(days=1),d.time(),d.timezone.utc) for s in days]
assert len(days)==len(set(days))==751
tz=ZoneInfo("America/New_York")
start=d.datetime(2019,1,3,tzinfo=d.timezone.utc)
end=d.datetime(2022,1,1,tzinfo=d.timezone.utc)
assert start==nextutc[0]
out={k:Counter() for k in ("H1","J1")}
for j in range((end-start)//d.timedelta(hours=1)):
 t=start+d.timedelta(hours=j)
 i=bisect.bisect_right(nextutc,t)-1
 assert i>=0
 z=rows[i]
 loc=t.astimezone(tz).date()
 age=(t.date()-days[i]).days
 mat=dt(z["maturityDate"])
 g="before_due_date" if loc<mat else "on_due_date" if loc==mat else "after_due_date"
 assert age>=1
 keys=[g,"total","age_ge_3"] if age>=3 else [g,"total"]
 if age>=3 and loc<mat:keys.append("age_ge_3_still_before_due")
 if not (z["lastUpdated"][:10]==z["operationDate"]):
  keys.append("version_after_operation_"+g)
  if z["lastUpdated"].startswith("2023-09-27"):keys.append("vintage_not_attested_"+g)
 out["H1"].update(keys)
 if t.hour==0:out["J1"].update(keys)
print(json.dumps(out,indent=2))
