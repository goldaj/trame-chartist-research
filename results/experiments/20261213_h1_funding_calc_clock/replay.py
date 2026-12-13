from pathlib import Path
from hashlib import sha256
import zipfile,io,csv,json
import numpy as np
H=3600000
stamp=lambda s:int(np.datetime64(s,"ms").astype(int))
a=[];pins={};rejected=0
for year in (2020,2021):
 for m in range(1,13):
    key=f"{year}-{m:02d}"
    p=Path("funding_sources")/f"BTCUSDT-fundingRate-{key}.zip"
    raw=p.read_bytes()
    h,n=Path(str(p)+".CHECKSUM").read_text().split();assert n.lstrip("*")==p.name and sha256(raw).hexdigest()==h
    pins[key]=h
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
      assert z.namelist()==[p.stem+".csv"]
      r=csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode()))
      assert r.fieldnames==["calc_time","funding_interval_hours","last_funding_rate"]
      for row in r:
        t=int(row["calc_time"]); interval=int(row["funding_interval_hours"]);rate=float(row["last_funding_rate"])
        if not stamp("2020")<=t<stamp("2022"):
            rejected+=1; continue
        assert np.isfinite(rate)
        a.append((t,interval,rate))
a=np.array(a); t=a[:,0].astype(np.int64)
assert (np.diff(t)>0).all()
nom=(t+4*H)//(8*H)*(8*H); off=t-nom
ok=(a[:,1]==8)&(abs(off)<=60_000)
calc=(t+2*H-1)//H*H; sched=nom+H
if not ok.all(): raise ValueError(f"{(~ok).sum()} nonstandard rows; protocol restricts comparison")
assert len(np.unique(nom))==len(nom)
grid=np.arange(stamp("2020"),stamp("2022"),H)
s=np.searchsorted(sched,grid,side="right")-1; c=np.searchsorted(calc,grid,side="right")-1
valid=(s>=0)&(c>=0); assert (s[valid]>=c[valid]).all()
d=valid&(s!=c)
v=d&(a[s,2]!=a[c,2])
print(json.dumps(dict(n=len(a),boundary_exclusions=rejected,pins=pins,offset_positive=int(sum(off>0)),
 offset_negative=int(sum(off<0)),offset_zero=int(sum(off==0)),offset_min=int(off.min()),offset_max=int(off.max()),
 first_origin_delay_hours={str(int(k)):int(w) for k,w in zip(*np.unique((calc-sched)//H,return_counts=True))},
 comparable_grid=int(sum(valid)),changed_events=int(sum(d)),changed_values=int(sum(v))),sort_keys=True))
