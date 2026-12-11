"""Fetch only dated public Coinbase BTC/USD daily windows before 2022, private raw."""
import datetime as dt, json, hashlib, sys, urllib.parse, urllib.request
from pathlib import Path
DATES=["2019-11-29T00:00:00Z","2020-08-31T00:00:00Z","2021-05-31T00:00:00Z","2021-12-31T23:59:59Z"]
STAMP=lambda s:int(dt.datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
END=STAMP("2022-01-01T00:00:00Z")
def run(path):
    path.mkdir(parents=True,exist_ok=True); feed={}; meta=[]
    for i,(l,r) in enumerate(zip(DATES,DATES[1:])):
        a,b=STAMP(l),STAMP(r);assert b<END and (b-a)//86400<300
        u="https://api.exchange.coinbase.com/products/BTC-USD/candles?"+urllib.parse.urlencode(dict(start=l,end=r,granularity=86400))
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"TRAME-research-source-check"}),timeout=10) as f:
            raw=f.read(200000)
        z=json.loads(raw)
        assert isinstance(z,list) and all(len(x)==6 and x[0]<END for x in z)
        keys=set()
        for x in z:
            ts,low,high,op,close,vol=x
            if not a<=ts<b:continue
            assert ts%86400==0 and ts not in keys and ts not in feed and 0<low<=min(op,close)<=max(op,close)<=high and vol>=0
            keys.add(ts);feed[ts]=x
        meta.append(dict(start=l,end=r,n_received=len(z),n_in_bounds=len(keys),sha256=hashlib.sha256(raw).hexdigest()))
        (path/f"response-{i}.json").write_bytes(raw)
    origins=range(STAMP("2020-01-01T00:00:00Z"),END,86400)
    complete=sum(all(t-i*86400 in feed for i in range(31)) for t in origins)
    strict=sum(all(t-i*86400 in feed for i in range(3,34)) for t in origins)
    clean=json.dumps([feed[k] for k in sorted(feed)],separators=(",",":"))+"\n"
    (path/"daily.json").write_text(clean)
    out=dict(spot="Coinbase BTC-USD",schema=["time","low","high","open","close","volume"],parts=meta,rows=len(feed),first=min(feed),last=max(feed),full_31_days_including_origin=complete,full_31_days_with_lag3=strict,cohort=len(origins),daily_sha256=hashlib.sha256(clean.encode()).hexdigest())
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
