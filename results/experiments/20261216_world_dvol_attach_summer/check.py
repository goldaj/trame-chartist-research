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
base=Path(sys.argv[2]).read_bytes()
assert sha256(base).hexdigest()=="ac174949d8eada40004f509a11039b0141f1e09c10c09a3e35d2f962c89f37d6"
panel={r[0]:r[1:] for r in json.loads(base)};assert len(panel)==3481
bad=set()
targets={}
for m in [7,8]:
 a=epoch(f"2021-{m:02}-01T00:00:00")
 mid=epoch(f"2021-{m:02}-16T00:00:00")
 end=epoch(f"2021-{m+1:02}-01T00:00:00")
 targets[f"m{m}_1"]=(a,mid)
 targets[f"m{m}_2"]=(mid,end-1)
targets["oct_a"]=(epoch("2021-10-16T00:00:00"),epoch("2021-10-20T00:00:00"))
targets["oct_b"]=(epoch("2021-10-20T00:00:00"),epoch("2021-10-23T00:00:00"))
out={"files":{}}
for k,(a,b) in targets.items():
 try:
  z,status,sha=request(a,b,"3600",k)
  rr=z["data"]
  vv={r[0]:r[1:] for r in rr if len(r)==5 and a<=r[0]<=b and r[0]%H==0 and all(math.isfinite(x) for x in r) and r[2]>=max(r[1],r[4]) and r[3]<=min(r[1],r[4]) and r[3]>0}
  assert len(vv)==len(rr)
  hits=vv.keys()&panel.keys()
  conflicts={t for t in hits if vv[t]!=panel[t]}
  bad.update(conflicts)
  out["files"][k]=dict(rows=len(vv),nominal=(b-a)//H+1,rows_new=len(vv)-len(hits),overlap=len(hits),conflict=len(conflicts),continuation=z["continuation"],sha256=sha)
  panel.update(vv)
 except Exception as e:
  out["files"][k]=dict(error=type(e).__name__,http=getattr(e,"code",None))
for t in bad:panel.pop(t,None)
out["verified_here"]=len(panel);out["missing"]={}
expected=set(range(epoch("2021-04-01T00:00:00"),limit-H,H));assert panel.keys()<=expected
for t in sorted(expected-panel.keys()):
 k=date(t)[:7]
 out["missing"][k]=out["missing"].get(k,0)+1
canonical=json.dumps(sorted((t,*row) for t,row in panel.items()),separators=(",",":")).encode()
(raw/"panel.json").write_bytes(canonical)
out["panel_sha256"]=sha256(canonical).hexdigest()
print(json.dumps(out,indent=2))
