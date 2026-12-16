from pathlib import Path
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from collections import Counter
import csv,io,sys,json,hashlib,datetime
path=Path(sys.argv[1])
start,end="2008-08-01","2021-12-31"
fred="https://fred.stlouisfed.org/graph/fredgraph.csv?"+urlencode({"id":"GVZCLS","cosd":start,"coed":end})
cboe="https://cdn-api.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv"
out={"requested_interval":[start,end],"urls":{"fred":fred,"cboe":cboe}}
try:
 with urlopen(Request(cboe,method="HEAD"),timeout=6) as h:
  out["cboe_head"]={"status":h.status,"content_type":h.headers.get("Content-Type"),"size":h.headers.get("Content-Length")}
except Exception as e:
 out["cboe_head"]={"error":type(e).__name__,"status":getattr(e,"code",None)}
try:
 with urlopen(fred,timeout=8) as h:
  f=io.TextIOWrapper(h,encoding="utf-8-sig")
  rr=csv.DictReader(f);assert rr.fieldnames in (["observation_date","GVZCLS"],["DATE","GVZCLS"])
  dat=[]; missing=Counter(); counts=Counter(); dates=set(); first=None; last=None
  for r in rr:
   d=r[rr.fieldnames[0]]
   assert start<=d<=end and (last is None or d>last)
   last=d
   if first is None:first=d
   v=r["GVZCLS"]
   if v in ("","."):missing[d[:4]]+=1;continue
   assert 0<float(v)<200
   assert datetime.date.fromisoformat(d).weekday()<5
   dat.append((d,v));dates.add(d);counts[d[:4]]+=1
  assert len(dates)>2000 and len(dates)==len(dat)
  raw=("session,gvz\n"+"\n".join(",".join(r) for r in dat)+"\n").encode()
  path.write_bytes(raw)
 out["fred_panel"]={"status":"ok","first":first,"last":last,"n":len(dates),"by_year":dict(counts),"explicit_missing_by_year":dict(missing),"canonical_sha256":hashlib.sha256(raw).hexdigest()}
 if len(sys.argv)>2:
  gl=Path(sys.argv[2]).read_bytes()
  assert hashlib.sha256(gl).hexdigest()=="5698867fe351d57961b8aca3fd6ec5bb00ee55c0feb6e7faa79b92d96051653e"
  other={r["session"] for r in csv.DictReader(io.StringIO(gl.decode())) if start<=r["session"]<=end}
  out["gld"]={"native":len(other),"matched":len(dates&other),"gvz_only":len(dates-other),"gld_only":len(other-dates)}
except Exception as e:
 out["fatal"]={"error":type(e).__name__,"status":getattr(e,"code",None),"detail":str(e)[:160]}
print(json.dumps(out,indent=2))
