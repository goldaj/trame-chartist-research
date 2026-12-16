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
halves=json.loads(Path(sys.argv[3]).read_text())
d0=Path(sys.argv[4])
out={"files":{},"conflicts":0,"overlap_checks":0};all_hours={}
bad=set()
def ingest(name,z,sha,a,b,expected=None):
 rows=z["data"];times=set(r[0] for r in rows)
 valid={r[0]:r[1:] for r in rows if a<=r[0]<=b and r[0]%H==0 and len(r)==5 and all(math.isfinite(x) for x in r) and r[2]>=max(r[1],r[4]) and r[3]<=min(r[1],r[4]) and r[3]>0}
 assert len(rows)==len(valid)==len(times)
 overlap=all_hours.keys()&valid.keys()
 bad.update(t for t in overlap if all_hours[t]!=valid[t])
 out["overlap_checks"]+=len(overlap)
 all_hours.update(valid)
 out["files"][name]=dict(rows=len(valid),sha256=sha,equals_parent=(sha==expected if expected else None),continuation=z["continuation"])
def dateprefix(m):return f"2021-{m:02}"
for m in [4,6,10]:
 k=dateprefix(m);a=epoch(k+"-01T00:00:00");mid=epoch(k+"-16T00:00:00");end=epoch(dateprefix(m+1)+"-01T00:00:00")
 for j,(aa,bb) in enumerate([(a,mid),(mid,end-1)],1):
  name=k+f"_half{j}"
  if "sha256" not in halves["halves"][name]:continue
  f=d0/(name+".json")
  data=f.read_bytes();sha=sha256(data).hexdigest()
  assert sha==halves["halves"][name]["sha256"]
  ingest(name,json.loads(data)["result"],sha,aa,bb,sha)
targets={"oct_week1":(epoch("2021-10-16T00:00:00"),epoch("2021-10-23T00:00:00")),
         "oct_week2":(epoch("2021-10-23T00:00:00"),epoch("2021-11-01T00:00:00")-1)}
for j in [5,7,8,9,11,12]:
 k=dateprefix(j)
 targets[k]=(epoch(k+"-01T00:00:00"),(epoch(dateprefix(j+1)+"-01T00:00:00") if j<12 else limit-H)-1)
for k,(a,b) in targets.items():
 try:
  z,status,sha=request(a,b,"3600",k)
  ingest(k,z,sha,a,b,base["months"].get(k,{}).get("sha256"))
 except Exception as e:
  out["files"][k]=dict(error=type(e).__name__,http=getattr(e,"code",None))
for t in bad:all_hours.pop(t,None)
out["conflicts"]=len(bad)
expected=set(range(epoch("2021-04-01T00:00:00"),limit-H,H))
assert all_hours.keys()<=expected
out["expected"]=len(expected);out["verified_here"]=len(all_hours)
out["missing"]={}
for t in sorted(expected-all_hours.keys()):
 k=date(t)[:7]
 out["missing"][k]=out["missing"].get(k,0)+1
canonical=json.dumps(sorted((t,*row) for t,row in all_hours.items()),separators=(",",":")).encode()
(raw/"panel.json").write_bytes(canonical)
out["panel_sha256"]=sha256(canonical).hexdigest()
print(json.dumps(out,indent=2))
