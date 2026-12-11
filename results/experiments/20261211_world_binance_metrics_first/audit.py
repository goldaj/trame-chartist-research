from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
from urllib.error import URLError
from pathlib import Path
from datetime import datetime,timedelta
from collections import Counter
import zipfile,io,csv,json,sys,hashlib
dates=("2019-12-01","2020-03-01","2020-09-01","2021-01-01","2021-06-01","2021-11-01","2021-12-31")
def read(u,n):
    with urlopen(u,timeout=5) as f:
        assert f.geturl()==u
        b=f.read(n+1)
    assert len(b)<=n
    return b
def go(d):
    assert d<"2022-01-01"
    pair="BTCUSDT"; name=f"{pair}-metrics-{d}"
    u=f"https://data.binance.vision/data/futures/um/daily/metrics/{pair}/{name}.zip"
    try:
        raw=read(u,150000)
        sha=hashlib.sha256(raw).hexdigest()
        assert sha==read(u+".CHECKSUM",512).decode().split()[0]
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert len(z.infolist())==1 and z.infolist()[0].file_size<=500000
            rows=list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
        t=[datetime.fromisoformat(x["create_time"]) for x in rows]
        a=datetime.fromisoformat(d)
        assert all(a<=i<a+timedelta(days=1) for i in t)
        assert all(x["symbol"]==pair for x in rows)
        fields={k:sum(x[k] not in ("","None","null") for x in rows) for k in rows[0] if k not in ("create_time","symbol")}
        if len(sys.argv)>1:
            dst=Path(sys.argv[1]);dst.mkdir(exist_ok=True,parents=True);(dst/(name+".zip")).write_bytes(raw)
        return d,dict(rows=len(t),timestamps=len(set(t)),cadence=dict(Counter(int((b-a).total_seconds()) for a,b in zip(t,t[1:]))), fields=fields,sha256=sha)
    except Exception as e:
        return d,dict(error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as p:
    for r in p.map(go,dates):print(json.dumps(r),flush=True)
