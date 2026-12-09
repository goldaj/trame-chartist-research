"""Bounded public archive audit, no prices or predictions emitted."""
import csv, io, json, sys, urllib.request, urllib.error, zipfile
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from itertools import groupby

ROOT="https://data.binance.vision/data/spot/daily/klines"
DAYS=["2020-08-27","2020-08-28","2020-09-01","2020-12-31","2021-05-19","2021-12-31"]
PROTOCOL="f3ed555ac84a19ed79a0cb0703f2a1eb1815a730"
MINUTE=60000


def fetch(url, cap):
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"TRAME-Research/1.0"})
        with urllib.request.urlopen(req,timeout=12) as res:
            data=res.read(cap+1)
            assert len(data)<=cap
            return res.status,data
    except urllib.error.HTTPError as e:
        return e.code,b""
    except (urllib.error.URLError,TimeoutError) as e:
        return f"transport:{type(e).__name__}",b""


def audit(symbol,day):
    lo=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*1000)
    stem=f"{symbol}-1m-{day}"
    url=f"{ROOT}/{symbol}/1m/{stem}.zip"
    status, data=fetch(url,350000)
    o={"http":status,"url":url}
    if status!=200:return o,None
    cs,ck=fetch(url+".CHECKSUM",512)
    o["checksum_http"]=cs
    if cs!=200:return o,None
    sha=sha256(data).hexdigest()
    digest,*fil=ck.decode().split()
    assert digest==sha and fil[0].lstrip("*")==stem+".zip"
    o["sha256"]=sha
    traded=[False]*1440;observed=set()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        assert z.namelist()==[stem+".csv"] and z.infolist()[0].file_size<=410000
        with z.open(stem+".csv") as f:
            for row in csv.reader(io.TextIOWrapper(f,encoding="utf-8")):
                assert len(row)==12
                t=int(row[0]); end=int(row[6]); i,rem=divmod(t-lo,MINUTE)
                assert 0<=i<1440 and rem==0 and end==t+MINUTE-1 and i not in observed
                assert (float(row[5])>0)==(int(row[8])>0)
                observed.add(i);traded[i]=int(row[8])>0
    assert observed
    o.update(rows=len(observed),initial_open_min=min(observed),final_open_min=max(observed),
             internal_missing=max(observed)-min(observed)+1-len(observed),
             traded=sum(traded),first_trade_open_min=next((i for i,v in enumerate(traded) if v),None),
             longest_no_trade=max((len(list(gr)) for flag,gr in groupby(traded[min(observed):max(observed)+1]) if not flag),default=0))
    return o,traded


def matched(btc,gold):
    age=999; ok=[]
    for traded in gold:
        age=0 if traded else age+1
        ok.append(age<=5)
    n=len(ok)
    native=sum(btc[j-1] and btc[j] and gold[j-1] and gold[j] for j in range(1,n))
    ffill=sum(btc[j-1] and btc[j] and ok[j-1] and ok[j] for j in range(1,n))
    return dict(strict=native,past_exchange_age_le_5m=ffill,denominator=n-1)


def run():
    assert matched([True]*10,[True]+[False]*9)==dict(strict=0,past_exchange_age_le_5m=5,denominator=9)
    results={}
    for i,day in enumerate(DAYS):
        g,gold=audit("PAXGUSDT",day)
        results[day]={"paxg":g}
        if i>=2:
            b,btc=audit("BTCUSDT",day)
            results[day]["btc"]=b
            if btc is not None and gold is not None:
                results[day]["matched"]=matched(btc,gold)
    return dict(protocol=PROTOCOL,source="Binance Vision spot archive",scoring=False,days=results)
if __name__=="__main__":
    Path(sys.argv[1]).write_text(json.dumps(run(),sort_keys=True,indent=2)+"\n")
