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
assert sha256(base).hexdigest()=="e6097b1b892559035207009d3d4963c0616ccc44203e6a035a90ff9878d62378"
panel={r[0]:r[1:] for r in json.loads(base)};assert len(panel)==5140
bad=set()
targets={}
for k,dates in {"d01_04":("12-01","12-04"),"d04_08":("12-04","12-08"),"d12_15":("12-12","12-15"),"d22_25":("12-22","12-25"),"d25_27":("12-25","12-27"),"d30_31":("12-30","12-31")}.items():
 a,b=(epoch("2021-"+d+"T00:00:00") for d in dates)
 if k=="d30_31": b+=22*H
 targets[k]=(a,b)
out={"files":{}}
for k,(a,b) in targets.items():
 try:
  z,status,sha=request(a,b,"3600",k)
  rr=z["data"]
  vv={r[0]:r[1:] for r in rr if len(r)==5 and a<=r[0]<=b and r[0]%H==0 and all(math.isfinite(x) for x in r) and r[2]>=max(r[1],r[4]) and r[3]<=min(r[1],r[4]) and r[3]>0}
  assert len(vv)==len(rr)
  assert all(t1-t0==H for t0,t1 in zip(sorted(vv),sorted(vv)[1:]))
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
