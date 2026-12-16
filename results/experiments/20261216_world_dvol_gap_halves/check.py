from urllib.request import urlopen, Request
from urllib.parse import urlencode
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json,sys,math

api="https://www.deribit.com/api/v2/public/get_volatility_index_data"
def epoch(s):
 return int(datetime.fromisoformat(s+"+00:00").timestamp()*1000)
def date(t):
 return datetime.fromtimestamp(t/1000,timezone.utc).isoformat()
raw=Path(sys.argv[1]);raw.mkdir(parents=True,exist_ok=True)
H=3600000
limit=epoch("2022-01-01T00:00:00")
def request(a,b,res,name):
 assert b+H<limit
 u=api+"?"+urlencode(dict(currency="BTC",start_timestamp=a,end_timestamp=b,resolution=res))
 with urlopen(Request(u,headers={"accept":"application/json"}),timeout=4) as r:
  data=r.read(1048576); code=r.status
 (raw/(name+".json")).write_bytes(data)
 z=json.loads(data)["result"]
 return z,code,sha256(data).hexdigest()
base=json.loads(Path(sys.argv[2]).read_text())
raw0=Path(sys.argv[3])
raw1=Path(sys.argv[4])
out={"halves":{},"combined":{},"cache":{}}
all_hours={}
for k,m in base["months"].items():
 if "sha256" not in m:continue
 p=raw0/(k+".json")
 state="missing" if not p.exists() else "match" if sha256(p.read_bytes()).hexdigest()==m["sha256"] else "mismatch"
 out["cache"][k]=state
for m in [4,6,10]:
 k=f"2021-{m:02}"
 a,mid,end=[epoch(s+"T00:00:00") for s in [k+"-01",k+"-16",f"2021-{m+1:02}-01"]]
 parts=[]
 for j,(aa,bb) in enumerate([(a,mid),(mid,end-1)],1):
  name=k+f"_half{j}"
  try:
   z,status,h=request(aa,bb,"3600",name)
   rows=z["data"];times=set(r[0] for r in rows)
   part={r[0]:r[1:] for r in rows if aa<=r[0]<=bb and r[0]%H==0 and len(r)==5 and all(math.isfinite(x) for x in r) and r[2]>=max(r[1],r[4]) and r[3]<=min(r[1],r[4]) and r[3]>0}
   parts.append(part)
   out["halves"][name]=dict(rows=len(rows),valid=len(part),bad_or_outside=len(times-part.keys()),duplicates=len(rows)-len(times),continuation=z["continuation"],sha256=h,http=status)
  except Exception as e:
   parts.append({})
   out["halves"][name]=dict(error=type(e).__name__,http=getattr(e,"code",None))
 overlap=parts[0].keys()&parts[1].keys()
 bad={t for t in overlap if parts[0][t]!=parts[1][t]}
 merged=parts[0]|parts[1]
 for u in bad: merged.pop(u)
 expected=set(range(a,end,H))
 out["combined"][k]=dict(expected=len(expected),valid=len(merged),holes=len(expected-merged.keys()),overlap=len(overlap),conflicting=len(bad))
 all_hours.update(merged)
out["checked_now"]=len(all_hours)
out["combined_documented_with_parent"]=len(all_hours)+base["hourly"]
p=raw1/"april.json"
if p.exists():
 b=p.read_bytes()
 assert sha256(b).hexdigest()=="113b990720b00841a2d0a7a4efc85bd85495167197e66439cfe9c231a8ef2dba"
 earlier={r[0]:r[1:] for r in json.loads(b)["result"]["data"]}
 o=all_hours.keys()&earlier.keys()
 out["early_april_check"]=dict(overlap=len(o),same=sum(all_hours[t]==earlier[t] for t in o))
p=raw0/"2021-06-15.json"
if p.exists():
 b=p.read_bytes()
 assert sha256(b).hexdigest()==base["cross"]["2021-06-15"]["sha256"]
 d=json.loads(b)["result"]["data"][0]
 c=[all_hours.get(d[0]+i*H) for i in range(24)]
 out["june_daily_check"]=None if None in c else all(abs(x-y)<=1e-8 for x,y in zip(d[1:],[c[0][0],max(a[1] for a in c),min(a[2] for a in c),c[-1][3]]))
print(json.dumps(out,indent=2))
