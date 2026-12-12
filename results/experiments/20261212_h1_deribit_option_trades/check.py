import csv,gzip,hashlib,io,json,re,sys,urllib.request
from datetime import datetime,timezone
from pathlib import Path
from collections import Counter
days=("2019-08-01","2020-03-01","2021-06-01")
limit=4*2**20
out={}
for d in days:
    url=f"https://datasets.tardis.dev/v1/deribit/trades/{d.replace('-','/')}/OPTIONS.csv.gz"
    try:
        with urllib.request.urlopen(url,timeout=15) as f:
            if f.headers.get("Content-Length") and int(f.headers["Content-Length"])>limit: raise ValueError("cap")
            raw=f.read(limit+1)
        if len(raw)>limit:raise ValueError("cap")
        r=csv.DictReader(io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(raw)),encoding="utf-8"))
        assert set(("exchange","symbol","timestamp","local_timestamp","id","side","amount"))<=set(r.fieldnames or [])
        c=Counter(); hor={k:set() for k in ("C","P")};seen=set();last=0
        start=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())*10**6
        for row in r:
            if not re.fullmatch(r"BTC-[^-]+-[^-]+-[CP]",row["symbol"]): continue
            t,l=int(row["timestamp"]),int(row["local_timestamp"])
            c["btc_rows"]+=1
            if l<last:c["nonmonotone"]+=1
            last=l
            key=row["symbol"],row["id"]
            if key[1] and key in seen:c["duplicate"]+=1
            if key[1]:seen.add(key)
            if row["side"] not in ("buy","sell") or not key[1] or float(row["amount"])<=0:c["invalid"]+=1;continue
            if not (start<=l<start+86400*10**6):c["out_of_day"]+=1;continue
            c["eligible"]+=1;c["receive_before_exchange"]+=l<t
            c["cross_hour"]+=t//(3600*10**6)!=l//(3600*10**6)
            hor[row["symbol"][-1]].add(l//(3600*10**6))
        H={k:len(v) for k,v in hor.items()}
        out[d]=dict(**c,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),type_hours=H,both_hours=len(hor["C"]&hor["P"]))
        if len(sys.argv)>1:(Path(sys.argv[1])/f"{d}.csv.gz").write_bytes(raw)
    except (OSError,ValueError,AssertionError) as err:
        out[d]={"status":type(err).__name__,"detail":str(err)[:110]}
print(json.dumps(out,sort_keys=True))
