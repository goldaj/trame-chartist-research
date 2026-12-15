from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError,URLError
from concurrent.futures import ThreadPoolExecutor
from threading import Lock,Event
import time,sys,hashlib,json
root=Path(sys.argv[1]);p=Path(sys.argv[2]);cache=Path(sys.argv[3])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"
dates=[d for d,v in json.loads(p.read_bytes()) if d[:7] == "2019-10" and d not in ("2019-10-03","2019-10-04")]
assert len(dates)<=46 and dates==sorted(set(dates))
root.mkdir(exist_ok=True,parents=True)
stop=Event();L=Lock();when=0.
def run(d):
    global when
    base=(cache/(d+'.json'))
    out=root/(d+'.json')
    try:
        if base.exists():b=base.read_bytes();status="cache"
        else:
            with L:
                if stop.is_set():return d,dict(status="not_attempted_rate_limit")
                time.sleep(max(0,when-time.monotonic()));when=time.monotonic()+.45
            with urlopen(f"https://cdn.cboe.com/data/us/options/market_statistics/daily/{d}_daily_options",timeout=5) as r:
                if r.headers.get('Retry-After'):stop.set()
                b=r.read(65537);status=str(r.status)
        if len(b)>65536:raise ValueError("too_large")
        z=json.loads(b);assert 'ratios' in z and 'SUM OF ALL PRODUCTS' in z
        out.write_bytes(b)
        return d,dict(status=status,sha=hashlib.sha256(b).hexdigest(),bytes=len(b))
    except HTTPError as e:
        if e.code==429 or e.headers.get('Retry-After'):stop.set()
        return d,dict(status=str(e.code))
    except (TimeoutError,URLError,ValueError,AssertionError) as e:
        return d,dict(status=type(e).__name__)
with ThreadPoolExecutor(max_workers=2) as W:r=dict(W.map(run,dates))
(root/'manifest.json').write_text(json.dumps(r,indent=2)+'\n')
from collections import Counter
print(dict(n=len(dates),status=Counter(z['status'] for z in r.values())))
