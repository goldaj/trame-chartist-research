from pathlib import Path
from datetime import datetime,timezone
from urllib.request import urlopen
from urllib.parse import urlencode
from hashlib import sha256
from decimal import Decimal as D
import json
def utc(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
a,b=utc("2020-10-01"),utc("2022-01-01")
day=86400
name="usdtusd"
url=f"https://www.bitstamp.net/api/v2/ohlc/{name}/?"+urlencode({"step":day,"limit":(b-a)//day+1,"start":a,"end":b-1})
def run():
    path=Path("tmp-world-usdt-daily/source.json")
    if path.exists():raw=path.read_bytes()
    else:
        with urlopen(url,timeout=12) as f:raw=f.read(250001)
        assert len(raw)<=250000
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(raw)
    j=json.loads(raw)["data"];assert j["pair"].lower().replace("/","")==name
    m={}
    lead=0
    for r in j["ohlc"]:
        t=int(r["timestamp"])
        assert t%day==0 and a-day<=t<b and t not in m
        if t==a-day:lead+=1;continue
        L,O,C,H,V=map(D,(r["low"],r["open"],r["close"],r["high"],r["volume"]))
        assert 0<L<=min(O,C)<=max(O,C)<=H and V>=0
        m[t]=V>0
    print("sha",sha256(raw).hexdigest(),"leading",lead,"requested",(b-a)//day)
    for lo,hi in [(a,utc("2021-01-01")),(utc("2021-01-01"),b),(a,utc("2020-12-11"))]:
        complete=[t for t in range(lo,hi,day) if m.get(t,False)]
        print(lo,hi,"expected",(hi-lo)//day,"found",sum(lo<=t<hi for t in m),"positive",len(complete),
                "first positive",datetime.fromtimestamp(min(complete),timezone.utc).date().isoformat() if complete else None)
if __name__=="__main__":run()
