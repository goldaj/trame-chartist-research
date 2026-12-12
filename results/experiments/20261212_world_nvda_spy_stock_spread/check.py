import hashlib, json, math, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError
from zoneinfo import ZoneInfo
A=1483228800
B=1640995200
PIN="53942c4de983ec30c3f543bf0021702a367b3d11b281a6d784a32b6e193142c1"
NY=ZoneInfo("America/New_York")
def get(symbol, fp):
    if fp:
        with Path(fp).open("rb") as f:raw=f.read(1_000_001)
    else:
        u=f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?period1={A}&period2={B}&interval=1d&events=split"
        try:
            with urlopen(Request(u,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=7) as r:
                if r.geturl()!=u:return {"state":"redirect"},{}
                raw=r.read(1_000_001)
        except URLError as e:return {"state":type(e).__name__,"code":getattr(e,"code",None)},{}
        except TimeoutError:return {"state":"TimeoutError"},{}
    assert len(raw)<=1_000_000
    sha=hashlib.sha256(raw).hexdigest()
    q=json.loads(raw)["chart"]["result"][0]
    meta=q["meta"]
    assert meta["symbol"]==symbol and meta["currency"]=="USD" and meta["exchangeTimezoneName"]=="America/New_York"
    stamps=q["timestamp"];assert stamps==sorted(set(stamps)) and all(A<=x<B for x in stamps)
    d={}
    for t,(o,h,l,c,v) in zip(stamps,zip(*(q["indicators"]["quote"][0][k] for k in ("open","high","low","close","volume")),strict=True),strict=True):
        z=datetime.fromtimestamp(t,NY); assert z.weekday()<5 and (z.hour,z.minute)==(9,30)
        assert all(math.isfinite(x) for x in (o,h,l,c,v)) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
        assert z.date() not in d
        d[z.date()]=(t,c)
    return dict(state="ok",sha256=sha,n=len(d),pin_matches=(sha==PIN) if symbol=="NVDA" else None),d

def counts(N,S,n):
    days=sorted(N.keys()|S.keys())
    nz=sum(1 for d in days if d in N and d in S)
    out={"n":0,"different":0,"both_up_nvda_under":0,"both_down_nvda_outperforms":0}
    for i in range(len(days)-n):
        w=days[i:i+n+1]
        if not all(d in N and d in S and N[d][0]==S[d][0] for d in w): continue
        if any((v-u).days>4 for u,v in zip(w,w[1:])): continue
        x=N[w[-1]][1]/N[w[0]][1]
        y=S[w[-1]][1]/S[w[0]][1]
        out["n"]+=1
        out["different"]+=int((x>1)!=(x>y))
        out["both_up_nvda_under"]+=int(y>x>1)
        out["both_down_nvda_outperforms"]+=int(y<x<1)
    return {"union":len(days),"common":nz,**out}
if __name__=="__main__":
    args=sys.argv[1:];assert len(args) in (0,2)
    a,N=get("NVDA",args[0] if args else None)
    b,S=get("SPY",args[1] if args else None)
    confirmed=bool(a.get("pin_matches") and b["state"]=="ok")
    print(json.dumps({"nvda":a,"spy":b,"admitted":confirmed,
      "comparison":{k:counts(N,S,k) for k in (1,5)} if confirmed else None},sort_keys=True))
