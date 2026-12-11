"""One Bitfinex USD spot daily historical TRAIN-coverage check."""
import datetime as dt, json, hashlib, sys, urllib.parse, urllib.request
from urllib.error import URLError
from pathlib import Path
day=86400000
def m(s):return int(dt.datetime.fromisoformat(s+"T00:00:00+00:00").timestamp()*1000)
a,b=m("2012-11-28"),m("2016-12-12")
p=dict(start=a,end=b-1,limit=1600,sort=1)
u="https://api-pub.bitfinex.com/v2/candles/trade:1D:tBTCUSD/hist?"+urllib.parse.urlencode(p)
def run(out):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"TRAME-research-source-check"}),timeout=14) as f:raw=f.read(200000)
    except URLError as e:
        print(json.dumps(dict(status="not_obtained",http=getattr(e,"code",None),reason=str(e.reason),query=p),sort_keys=True));return
    rows=json.loads(raw)
    assert isinstance(rows,list) and all(isinstance(z,list) and len(z)==6 for z in rows)
    d={}
    for ts,op,close,hi,lo,v in rows:
        assert a<=ts<b and ts%day==0 and ts not in d and 0<lo<=min(op,close)<=max(op,close)<=hi and v>=0
        d[ts]=[ts//1000,lo,hi,op,close,v]
    days=range(m("2013-01-01"),b,day)
    closed={x+day for x in d}
    n=sum(all(x-j*day in closed for j in range(3,34)) for x in days)
    gaps=sum((y-x)//day-1 for x,y in zip(sorted(d),sorted(d)[1:]))
    out.mkdir(parents=True,exist_ok=True)
    (out/"response.json").write_bytes(raw)
    clean=json.dumps([d[t] for t in sorted(d)],separators=(",",":"))+"\n"
    (out/"daily.json").write_text(clean)
    print(json.dumps(dict(status="ok",query=p,schema=["time","low","high","open","close","volume"],rows=len(d),cohort=len(days),internal_missing_days=gaps,eligible_31_day_lag3=n,first=min(d),last=max(d),sha256=hashlib.sha256(raw).hexdigest(),normalized_sha256=hashlib.sha256(clean.encode()).hexdigest()),sort_keys=True))
if __name__=="__main__":run(Path(sys.argv[1]))
