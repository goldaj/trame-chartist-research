import hashlib, json, math
from datetime import datetime, timezone
from pathlib import Path
from statistics import median

def date(s):
    return int(datetime.fromisoformat(s[:10]).replace(tzinfo=timezone.utc).timestamp())
D=86400
def sign(x):
    return (x>0)-(x<0)
raw=Path("direct.json").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="8d1822c711104587ecbb41c4e6041940e68e5a40df60a030473d434966e8ae05"
ref=Path("../tmp-world-usdt-reference/data_strict.json").read_bytes()
assert hashlib.sha256(ref).hexdigest()=="fe326bc1c6cd912f428646f46768f815b270211b5bd11cc0de88bc3824fcaa4c"
rows=json.loads(raw)
assert isinstance(rows,list)
R={date(x["time"])+D:float(x["PriceUSD"]) for x in json.loads(ref)["data"]}
p={}
for t,l,h,o,c,v in rows:
    if not date("2021-04-28")<=t<date("2021-12-30"):
        continue
    assert t%D==0 and t+D<date("2022-01-01") and t+D not in p
    if 0<l<=min(o,c)<=max(o,c)<=h and v>0:
        p[t+D]=c
match=sorted(p.keys()&R.keys())
assert match
err=[abs(math.log(p[t]/R[t]))*1e4 for t in match]
days=[t for t in match if t-D in p and t-D in R]
print(dict(raw=len(rows),bars=len(p),paired=len(match),pairs=len(days),median_pb=median(err),
          sign_equal=sum(sign(p[t]-p[t-D])==sign(R[t]-R[t-D]) for t in days),sha256=hashlib.sha256(raw).hexdigest()))
