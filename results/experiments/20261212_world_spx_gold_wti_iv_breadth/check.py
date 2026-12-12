from datetime import datetime,date,timedelta
from pathlib import Path
import math,json,csv,hashlib,sys,urllib.request,urllib.error
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
P="https://cdn-api.cboe.com/api/global/us_indices/daily_prices/"
kinds=("VIX","GVZ","OVX")
limit=date(2022,1,1);start=date(2017,1,1)
def get(k):
 try:
    with urllib.request.urlopen(P+k+"_History.csv",timeout=12) as r:
        head=next(csv.reader([r.readline(3000).decode("utf-8-sig")]))
        assert head[0].lower()=="date";j=head.index(k if k in head else "CLOSE")
        h=hashlib.sha256();d={};past=None
        for _ in range(12000):
            row=r.readline(3000)
            if not row: break
            dl=row.split(b",",1)[0].decode("ascii");dt=datetime.strptime(dl,"%m/%d/%Y").date()
            if dt>=limit:break
            assert past is None or dt>past;past=dt
            n=next(csv.reader([row.decode("ascii")]))[j]
            if n not in ("",".") and float(n)>0 and dt>=start:d[dt]=float(n)
            h.update(row)
    return d,dict(n=len(d),sha=h.hexdigest())
 except urllib.error.HTTPError as e:return {},dict(error=e.code)
 except (OSError,ValueError,AssertionError) as e:return {},dict(error=type(e).__name__)
with ThreadPoolExecutor(max_workers=3) as pool:
    rs=list(pool.map(get,kinds))
out=dict(sources={k:r[1] for k,r in zip(kinds,rs)})
if all(r[0] for r in rs):
    seq=[r[0] for r in rs];pairs=[]
    for a in seq:
        v=sorted(a);pairs.append(set(zip(v,v[1:])))
    dd=sorted(set.intersection(*pairs)); counts=Counter();q=[]
    for s,t in dd:
        if t+timedelta(days=1)>=limit:continue
        roc=[math.log(z[t]/z[s]) for z in seq];up=[z>0 for z in roc]
        counts[sum(up)]+=1
        counts["two_without_sp"]+=not up[0] and up[1] and up[2]
        counts["sp_alone"]+=up[0] and not up[1] and not up[2]
        q.append([str(t),*[z[t] for z in seq],*[z[s] for z in seq]])
    raw=json.dumps(q,separators=(",",":")).encode()
    if len(sys.argv)>1:Path(sys.argv[1]).write_bytes(raw)
    out.update(counts=counts,n=len(q),cache_sha256=hashlib.sha256(raw).hexdigest())
print(json.dumps(out))
