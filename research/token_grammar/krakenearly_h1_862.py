"""H1-862: bounded activity samples on Kraken XBT/USD before 2017."""
import csv,gzip,json,sys,time
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlencode

PROTOCOL="c1e4c783284113291d31c9dd29dc1cb2d0b27e13"
DAYS=("2013-12-03","2014-06-11","2016-10-12")
ENDPOINT="https://api.kraken.com/0/public/Trades"
MAX=256*1024
RESERVE=1640995200

def epoch(x):return int(datetime.fromisoformat(x+"+00:00").timestamp())

def parse(raw):
    obj=json.loads(raw,parse_float=Decimal)
    if obj["error"]:raise ValueError("provider")
    res=obj["result"]
    keys=set(res)-{"last"}
    if keys!={"XXBTZUSD"} and keys!={"XBTUSD"}:raise ValueError("pair")
    rows=res[keys.pop()]
    stamps=[Decimal(x[2]) for x in rows]
    if stamps and any(t>=RESERVE for t in stamps):raise RuntimeError("outside historical scope")
    if len(stamps)>1000 or any(a>b for a,b in zip(stamps,stamps[1:])):
        raise ValueError("bad provider order")
    ids=[x[6] if len(x)>6 else None for x in rows]
    return int(res["last"]),list(zip(stamps,ids))

def check():
    fixture=b'{"error":[],"result":{"XXBTZUSD":[["1","1",1500000000.1,"b","l","",1]],"last":"1500000000100000000"}}'
    cur,r=parse(fixture)
    assert cur==1500000000100000000 and r[0][0]==Decimal("1500000000.1")
    try:parse(fixture.replace(b"1500000000.1",b"1640995200"))
    except RuntimeError:pass
    else:raise AssertionError

def fetch(url):
    req=Request(url,headers={"User-Agent":"TRAME-historical-qualification/1.0"})
    with urlopen(req,timeout=12) as res:
        body=res.read(MAX+1)
        if len(body)>MAX:raise ValueError("byte cap")
        return body

def sample(d,path,collect):
    start=epoch(d+"T00:00:00");end=start+7200
    cur=start*10**9-1
    all_ts=[];sha=[];pages=[];ids=set();over=False;last=None;block=None
    for i in range(3):
        file=path/f"{d}-{i+1}.json"
        try:
            if collect:
                if file.exists():raise ValueError("destination exists")
                if i or d!=DAYS[0]:time.sleep(1.25)
                raw=fetch(ENDPOINT+"?"+urlencode({"pair":"XBTUSD","since":str(cur),"count":"1000"}))
            else:
                err=path/f"{d}-{i+1}.error"
                if err.exists():
                    block=err.read_text();break
                raw=file.read_bytes()
            new,rows=parse(raw)
            if rows and (rows[0][0]<Decimal(cur)/Decimal(10**9)-Decimal(".000001") or
                         (all_ts and rows[0][0]<all_ts[-1][0])):
                raise ValueError("cursor chronology")
            if new<=cur:raise ValueError("non-advancing cursor")
            if collect:file.write_bytes(raw)
            cur=new;sha.append(sha256(raw).hexdigest());pages.append(len(rows))
            for timestamp,ticket in rows:
                if ticket is not None:
                    if ticket in ids:continue
                    ids.add(ticket)
                all_ts.append((timestamp,ticket))
            if rows and rows[-1][0]>=end:
                over=True;break
        except RuntimeError:
            raise
        except Exception as e:
            block=type(e).__name__+(f":{e.code}" if hasattr(e,"code") else "")
            if collect:(path/f"{d}-{i+1}.error").write_text(block)
            break
    last=all_ts[-1][0] if all_ts else None
    cover=[]
    for h in range(2):
        t=start+3600*h
        full=(last is not None and last>=t+3600)
        z=[x for x,v in all_ts if t<=x<t+3600]
        cover.append(dict(hour_utc=h,complete=full,nonempty_minutes=len({int(w)//60 for w in z}) if full else None,
                          rows_in_range=len(z) if full else None))
    return dict(pages=pages,sha256=sha,completed_window=over,coverage=cover,blocked=block)

def bitstamp_activity(d,path):
    with gzip.open(path/f"BTCUSD_bitstamp_1min_{d[:4]}.csv.gz","rt") as f:
        rows=csv.reader(f)
        assert next(rows)[:6]==["datetime_utc","open","high","low","close","volume"]
        start=d+" 00:00:00";end=d+" 02:00:00"
        v=[[],[]]
        for r in rows:
            if r[0]>=end:break
            if r[0]>=start:v[int(r[0][11:13])].append(float(r[5])>0)
    return [{"rows":len(i),"nonempty_minutes":sum(i)} for i in v]

def main(path,argv):
    check();path.mkdir(parents=True,exist_ok=True)
    data={d:dict(kraken=sample(d,path,argv=="fetch"),bitstamp=bitstamp_activity(d,Path("input"))) for d in DAYS}
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                source=ENDPOINT,data=data,fit=False,cost_cap_calls=9)

if __name__=="__main__":
    v=main(Path(sys.argv[1]),sys.argv[2])
    Path(sys.argv[3]).write_text(json.dumps(v,indent=2,sort_keys=True)+"\n")
