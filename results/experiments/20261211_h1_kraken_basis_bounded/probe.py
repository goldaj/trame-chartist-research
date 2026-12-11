from urllib.request import urlopen
from urllib.error import URLError,HTTPError
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,sys,hashlib
a=Path(sys.argv[1]);a.mkdir(exist_ok=True,parents=True)
ts=lambda k:int(datetime.fromisoformat(k).replace(tzinfo=timezone.utc).timestamp())
out={}
for d in ("2018-09-10","2021-08-02"):
 start=ts(d);end=start+48*3600
 for kind in ("funding","future-basis","open-interest"):
  url=f"https://futures.kraken.com/api/charts/v1/analytics/PI_XBTUSD/{kind}?since={start}&to={end}&interval=3600"
  key=d+"-"+kind
  try:
   with urlopen(url,timeout=5) as r:
    assert r.geturl()==url
    b=r.read(80001);assert len(b)<=80000
   x=json.loads(b);q=x.get("result")
   if not isinstance(q,dict):out[key]={"bad_shape":True};continue
   t=q.get("timestamp",[]);assert all(start<=v<=end and v%3600==0 for v in t)
   assert t==sorted(set(t));cols=q.get("data") or {}
   if isinstance(cols,dict):
    qn={k:sum(v is not None and (not isinstance(v,list) or any(x is not None for x in v)) for v in col) for k,col in cols.items() if isinstance(col,list)}
   else:qn={"non_missing_rows":sum(v is not None for v in cols)}
   out[key]=dict(rows=len(t),columns=qn,sha256=hashlib.sha256(b).hexdigest())
   (a/f"{key}.json").write_bytes(b)
  except (URLError,TimeoutError,ValueError,TypeError,AssertionError) as e:
   out[key]={"error":type(e).__name__,"code":getattr(e,"code",None)}
print(json.dumps(out,indent=2))
