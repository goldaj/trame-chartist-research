from datetime import datetime,date
import json,csv,hashlib,urllib.request
from concurrent.futures import ThreadPoolExecutor
urls={"vix9d":"https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv",
"vix3m":"https://fred.stlouisfed.org/graph/fredgraph.csv?id=VXVCLS&cosd=2011-01-01&coed=2021-12-31"}
start=date(2013,10,2);end=date(2022,1,1)
def get(obj):
 k,url=obj
 try:
    with urllib.request.urlopen(url,timeout=12) as r:
        head=next(csv.reader([r.readline(3000).decode("utf-8-sig")]))
        assert head[0].lower() in ("date","observation_date")
        j=head.index("CLOSE" if k=="vix9d" else "VXVCLS")
        h=hashlib.sha256();d={};past=None; raw_n=0
        while raw_n<5000:
            row=r.readline(3000)
            if not row: break
            dl=row.split(b",",1)[0].decode("ascii"); dt=datetime.strptime(dl,"%m/%d/%Y").date() if "/" in dl else date.fromisoformat(dl)
            if dt>=end:break
            assert past is None or dt>past
            past=dt
            n=next(csv.reader([row.decode("ascii")]))[j];raw_n+=1
            if n not in ("",".") and float(n)>0:d[dt]=float(n)
            h.update(row)
    return k,d,dict(n=len(d),first=str(min(d)),last=str(max(d)),archive_prelaunch=sum(v<start for v in d),sha=h.hexdigest())
 except (OSError,ValueError,AssertionError,KeyError) as e:
    return k,{},dict(error=type(e).__name__)
with ThreadPoolExecutor(max_workers=2) as pool:
    k=list(pool.map(get,urls.items()))
out={a:c for a,b,c in k}
if all(b for a,b,c in k):
    (a,c)=[b for a,b,c in k]
    common=a.keys()&c.keys()
    good={t for t in common if start<=t<end}
    out["common"]=dict(prelaunch=sum(v<start for v in common),usable=len(good),
                        contango=sum(a[t]<c[t] for t in good),first=str(min(good)),last=str(max(good)))
print(json.dumps(out,sort_keys=True))
