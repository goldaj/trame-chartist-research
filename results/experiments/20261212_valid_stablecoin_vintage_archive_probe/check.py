from urllib.request import urlopen,Request
from urllib.parse import urlencode
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
windows=[("2020-03-09","2020-03-18"),("2021-12-13","2021-12-21")]
def check(args):
    asset,start,end=args
    u="https://api.github.com/repos/coinmetrics/data/commits?"+urlencode({"path":f"csv/{asset}.csv","since":start+"T00:00:00Z","until":end+"T23:59:59Z","per_page":4})
    try:
        req=Request(u,headers={"Accept":"application/vnd.github+json","User-Agent":"Historical-data-audit"})
        with urlopen(req,timeout=10) as f:
            raw=f.read(100001)
        assert len(raw)<=100000
        x=json.loads(raw)
        assert isinstance(x,list)
        info=[dict(sha=i["sha"],date=i["commit"]["committer"]["date"]) for i in x]
        assert all(start<=r["date"][:10]<=end for r in info)
        return dict(asset=asset,start=start,end=end,sha=sha256(raw).hexdigest(),commits=info)
    except URLError as e:
        return dict(asset=asset,start=start,end=end,error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as pool:
    print(json.dumps(list(pool.map(check,[(k,a,b) for a,b in windows for k in ("usdc","usdt")]))))
