"""ETH/USD spot source qualification, strictly before 2022."""
import datetime as dt, json, hashlib, sys, urllib.parse, urllib.request
from urllib.error import URLError
from pathlib import Path
day=86400000
def m(s):return int(dt.datetime.fromisoformat(s+"T00:00:00+00:00").timestamp()*1000)
def get(out,a,b,origins):
    assert b<=m("2022-01-01")
    p=dict(start=a,end=b-1,limit=1000,sort=1)
    u="https://api-pub.bitfinex.com/v2/candles/trade:1D:tETHUSD/hist?"+urllib.parse.urlencode(p)
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"TRAME-research-source-check"}),timeout=11) as f:raw=f.read(200000)
    except (URLError,TimeoutError) as e:
        return dict(status="not_obtained",http=getattr(e,"code",None),reason=str(getattr(e,"reason",e)),query=p)
    rows=json.loads(raw)
    assert isinstance(rows,list) and all(isinstance(z,list) and len(z)==6 for z in rows)
    d={}
    for ts,op,close,hi,lo,v in rows:
        assert a<=ts<b and ts%day==0 and ts not in d and 0<lo<=min(op,close)<=max(op,close)<=hi and v>=0
        d[ts]=[ts//1000,lo,hi,op,close,v]
    if not d:return dict(status="empty",query=p)
    ct={t+day for t in d}
    n=sum(all(x-j*day in ct for j in range(3,34)) for x in origins)
    out.mkdir(parents=True,exist_ok=True)
    (out/"response.json").write_bytes(raw)
    clean=json.dumps([d[t] for t in sorted(d)],separators=(",",":"))+"\n"
    (out/"daily.json").write_text(clean)
    return dict(status="ok",query=p,rows=len(d),cohort=len(origins),eligible_31_day_lag3=n,first=min(d),last=max(d),sha256=hashlib.sha256(raw).hexdigest(),normalized_sha256=hashlib.sha256(clean.encode()).hexdigest())
def run(out):
    start=m("2015-08-01");mid=m("2016-12-12");b=m("2022-01-01")
    train=get(out/"train",start,mid,range(m("2016-01-01"),mid,day))
    test=get(out/"monitor",m("2019-11-28"),b,range(m("2020-01-01"),b,day))
    print(json.dumps(dict(pair="ETH/USD spot Bitfinex",schema=["time","low","high","open","close","volume"],train=train,monitor=test),sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
