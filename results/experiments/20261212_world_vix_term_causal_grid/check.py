from datetime import datetime,date,timedelta
from pathlib import Path
import json,csv,hashlib,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
P="https://cdn-api.cboe.com/api/global/us_indices/daily_prices/"
pins={"VIX9D":"1b6f3cfe10aea3dff448fdf46c4c1cca06d70fa5b46c56e95b046e62239cbd49","VIX3M":"d82ebd46cfb6281f56824dc72cdf3ed252db4eaa520798f356c895c720c1c293"}
limit=date(2022,1,1);start=date(2013,10,2)
def get(k):
    with urllib.request.urlopen(P+k+"_History.csv",timeout=12) as r:
        head=next(csv.reader([r.readline(3000).decode("utf-8-sig")]))
        assert head[0].lower()=="date";j=head.index("CLOSE")
        h=hashlib.sha256();d={};past=None
        for _ in range(6000):
            row=r.readline(3000)
            if not row: break
            dl=row.split(b",",1)[0].decode("ascii");dt=datetime.strptime(dl,"%m/%d/%Y").date()
            if dt>=limit:break
            assert past is None or dt>past;past=dt
            n=next(csv.reader([row.decode("ascii")]))[j]
            if n not in ("",".") and float(n)>0 and dt>=start:d[dt]=float(n)
            h.update(row)
    assert h.hexdigest()==pins[k]
    return d
with ThreadPoolExecutor(max_workers=2) as pool:
    a,b=pool.map(get,pins)
dt=sorted(a.keys()&b.keys());assert len(dt)==2078
day=timedelta(days=1)
sig={t:int(a[t]>b[t])-int(a[t]<b[t]) for t in dt}
fresh={t+day:s for t,s in sig.items() if t+day<limit}
lag={t+2*day:s for t,s in sig.items() if t+2*day<limit}
common=fresh.keys()&lag.keys()
runs=con=0;skips=0
for t,s in sig.items():
    if s>0:
        runs+=1
        if runs==2:
            skips+=int(t-prev!=day)
            if t+day<limit:con+=1
    else:runs=0
    prev=t
if len(sys.argv)>1:
    p=Path(sys.argv[1])
    payload=json.dumps([[str(x),a[x],b[x]] for x in dt],separators=(",",":")).encode()
    p.write_bytes(payload)
else:payload=json.dumps([[str(x),a[x],b[x]] for x in dt],separators=(",",":")).encode()
print(json.dumps(dict(fresh=len(fresh),lag=len(lag),common=len(common),changed=sum(fresh[x]!=lag[x] for x in common),
    con=con,gap_con=skips,cache_sha256=hashlib.sha256(payload).hexdigest()),sort_keys=True))
