from datetime import datetime,date
import json,csv,hashlib,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
P="https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv"
F="https://fred.stlouisfed.org/graph/fredgraph.csv?id=VXVCLS&cosd=2011-01-01&coed=2021-12-31"
start=date(2013,10,2);end=date(2022,1,1)
def get(arg):
 url,col=arg
 try:
    with urllib.request.urlopen(url,timeout=12) as r:
        head=next(csv.reader([r.readline(3000).decode("utf-8-sig")]))
        assert head[0].lower() in ("date","observation_date")
        j=head.index(col)
        h=hashlib.sha256();d={};past=None
        for _ in range(6000):
            row=r.readline(3000)
            if not row: break
            dl=row.split(b",",1)[0].decode("ascii"); dt=datetime.strptime(dl,"%m/%d/%Y").date() if "/" in dl else date.fromisoformat(dl)
            if dt>=end:break
            assert past is None or dt>past
            past=dt
            n=next(csv.reader([row.decode("ascii")]))[j]
            if n not in ("",".") and float(n)>0 and dt>=start:d[dt]=float(n)
            h.update(row)
    return d,dict(n=len(d),sha=h.hexdigest())
 except urllib.error.HTTPError as e:return {},dict(error=e.code)
 except (OSError,ValueError,AssertionError,KeyError) as e:
    return {},dict(error=type(e).__name__)
with ThreadPoolExecutor(max_workers=2) as pool:
    (p,r),(f,s)=pool.map(get,[(P,"CLOSE"),(F,"VXVCLS")])
out=dict(cboe=r,fred=s);c=p.keys()&f.keys()
if c:
    out["common"]=dict(n=len(c),equals=sum(p[t]==f[t] for t in c),largest=max(abs(p[t]-f[t]) for t in c))
print(json.dumps(out,sort_keys=True))
