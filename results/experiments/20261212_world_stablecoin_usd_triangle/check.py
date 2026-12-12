from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from decimal import Decimal as D
from statistics import median
import csv,io,zipfile,json,sys
o=Path(sys.argv[1]); zpath=Path(sys.argv[2])
h=3600; stamp=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
lo=stamp("2021-12-13");hi=stamp("2021-12-16")
pins={"usdcusd":"cac97e06bb1115baa87ed76ac94b5cd5224b5bd594a24a94c941effb1858dbc3",
      "usdtusd":"6f79005b9ad6579f4f5aad9806047176f4331979e866449ab46bac88e206ba60"}
def load(k):
    b=(o/(k+".json")).read_bytes();assert sha256(b).hexdigest()==pins[k]
    q=json.loads(b)["data"]
    assert q["pair"].lower().replace("/","")==k
    rs=q["ohlc"]
    return {int(r["timestamp"])+h:D(r["close"]) for r in rs if lo<=int(r["timestamp"])<hi and D(r["volume"])>0}
a=load("usdcusd");b=load("usdtusd")
assert sha256(zpath.read_bytes()).hexdigest()=="01a9f538cddc63f43b75dd196cdfc6890bc4380daa3c88fd943b58b607ead167"
with zipfile.ZipFile(zpath) as z:
    names=z.namelist();assert names==["USDCUSDT-1h-2021-12.csv"]
    rows=list(csv.reader(io.StringIO(z.read(names[0]).decode())))
c={}
for r in rows:
    u=int(r[0]); end=int(r[6])
    if not lo*1000<=u<hi*1000:continue
    assert u%(h*1000)==0 and end==u+h*1000-1
    if D(r[5])>0 and int(r[8])>0:c[(end+1)//1000]=D(r[4])
t=sorted(set(a)&set(b)&set(c)); m=[z for z in t if z-h in a and z-h in b]
def band(v):return (v>D("1.0005"))-(v<D(".9995"))
def stats(fun,x):
    errs=sorted(float(10000*abs(fun(z)-c[z])) for z in x)
    return dict(n=len(x),agree=sum(band(fun(z))==band(c[z]) for z in x),abs_med_bp=median(errs),
                abs_p90_bp=errs[(9*len(errs)+9)//10-1])
print(json.dumps(dict(all=stats(lambda z:a[z]/b[z],t),matched={k:stats(f,m) for k,f in
   [("fresh",lambda z:a[z]/b[z]),("lag",lambda z:a[z-h]/b[z-h]),("usd_as_usdt",lambda z:a[z])]},
   direct_outside=sum(band(c[z])!=0 for z in m)),sort_keys=True))
