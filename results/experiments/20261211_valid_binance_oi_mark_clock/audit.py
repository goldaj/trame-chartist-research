from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
from decimal import Decimal
import csv,io,zipfile,sys,json,hashlib
M=300
def load(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.infolist())==1 and z.infolist()[0].file_size<=500000
        return z.read(z.namelist()[0]).decode()
def read(u,n):
    with urlopen(u,timeout=6) as f:
        assert f.geturl()==u
        b=f.read(n+1)
    assert len(b)<=n
    return b
def go(p):
    d=p.stem[-10:];assert d<"2022-01-01"
    a=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
    url=f"https://data.binance.vision/data/futures/um/daily/markPriceKlines/BTCUSDT/5m/BTCUSDT-5m-{d}.zip"
    try:
        raw=read(url,150000);sha=hashlib.sha256(raw).hexdigest()
        assert sha==read(url+".CHECKSUM",512).decode().split()[0]
        if len(sys.argv)>2:
            dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True,parents=True);(dst/f"{d}-mark.zip").write_bytes(raw)
        mark={}
        for x in csv.reader(io.StringIO(load(raw))):
            if not x[0].isdigit():continue
            t=int(x[0])//1000
            assert a<=t<a+86400 and t%M==0 and t not in mark
            mark[t]=(Decimal(x[1]),Decimal(x[4]))
        val={}
        for r in csv.DictReader(io.StringIO(load(p.read_bytes()))):
            t=int(datetime.fromisoformat(r["create_time"]).replace(tzinfo=timezone.utc).timestamp())
            assert a<=t<a+86400 and t%M==0
            q,v=Decimal(r["sum_open_interest"]),Decimal(r["sum_open_interest_value"])
            x=v/q
            if t in val:assert x==val[t]
            val[t]=x
        c=Counter(); deviations={k:[] for k in ("open","close","prev_close","next_open")}
        for t,x in val.items():
            if not (t-M in mark and t in mark and t+M in mark):continue
            arms=dict(open=mark[t][0],close=mark[t][1],prev_close=mark[t-M][1],next_open=mark[t+M][0])
            errors={k:abs(x-v)/v*10000 for k,v in arms.items()}
            for k,v in errors.items():
                deviations[k].append(float(v));c[k+"_under_1bp"]+=v<1
        from statistics import median
        return d,dict(n=len(deviations["open"]),markhash=sha,counts=dict(c),median_bps={k:median(v) for k,v in deviations.items()})
    except Exception as e:
        return d,dict(error=type(e).__name__,status=getattr(e,"code",None))
paths=sorted(Path(sys.argv[1]).glob("*.zip"))
with ThreadPoolExecutor(max_workers=2) as p:
    for r in p.map(go,paths):print(json.dumps(r),flush=True)
