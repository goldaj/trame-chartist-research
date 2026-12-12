from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from csv import DictReader
import hashlib,gzip,io,json,sys,math,urllib.request
from pathlib import Path
DATES=("2019-10-01","2019-12-01","2020-04-01","2020-07-01","2020-10-01","2021-02-01","2021-04-01","2021-10-01")
CAP=2**21;H=3600*10**6
def fetch(d):
    url=f"https://datasets.tardis.dev/v1/deribit/trades/{d.replace('-','/')}/OPTIONS.csv.gz"
    try:
        with urllib.request.urlopen(url,timeout=12) as f:
            if int(f.headers.get("Content-Length",0))>CAP:raise ValueError("taille")
            raw=f.read(CAP+1)
        if len(raw)>CAP:raise ValueError("taille")
        return d,raw,None
    except (OSError,ValueError) as e:
        return d,None,str(e)[:100]
def audit(d,raw):
    day=datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    s=int(day.timestamp())*10**6
    seen=set();short=set();long=set()
    cross=invalid=dups=total=expired=0
    with gzip.open(io.BytesIO(raw),"rt",newline="") as f:
        for r in DictReader(f):
            v=r["symbol"].split("-")
            if len(v)!=4 or (v[0],v[-1]) not in (("BTC","C"),("BTC","P")):continue
            u,t=(int(r[k]) for k in ("local_timestamp","timestamp"))
            q=float(r["amount"])
            if not (s<=u<s+24*H and r["id"] and r["side"] in ("buy","sell") and q>0 and math.isfinite(q)):
                invalid+=1;continue
            k=r["symbol"],r["id"]
            if k in seen:dups+=1;continue
            seen.add(k);total+=1;cross+=u//H!=t//H
            e=(datetime.strptime(v[1],"%d%b%y").date()-day.date()).days
            if e<1:expired+=1;continue
            (short if e<=7 else long).add((u-s)//H)
    return dict(n=total,paired_hours=len(short&long),invalid=invalid,duplicates=dups,cross_hour=cross,
                excluded_expiry=expired,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
root=Path(sys.argv[1]) if len(sys.argv)>1 else None
with ThreadPoolExecutor(max_workers=3) as pool:
    for d,raw,error in pool.map(fetch,DATES):
        if raw is None:res=dict(error=error)
        else:
            try:res=audit(d,raw)
            except (OSError,ValueError,KeyError) as e:res=dict(error=str(e)[:100])
            else:
                if root is not None:(root/(d+".csv.gz")).write_bytes(raw)
        print(d,json.dumps(res,sort_keys=True),flush=True)
