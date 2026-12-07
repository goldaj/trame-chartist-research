"""Public matched six-hour coverage, no outcomes or fitting."""
import argparse,csv,json
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from zipfile import ZipFile
from research.s3r_d1 import sixtape_d1_252 as s
PROTOCOL="76e33d46109770bf949e0736d870e3915e23626c"
PINS={"2019-11-14":"c9b8e640cd4e1206ee558d016c0417ba756d8752bcbd248b27dba2f72a46e63a",
      "2019-12-12":"aafefc98a77e2e299cbc36b4fedee89226e4abbd57290b968545f359fe8bd67a"}

def qualify(date,pin,fetch):
    start=int(datetime.fromisoformat(date+"T18:00:00").replace(tzinfo=timezone.utc).timestamp()*1000)
    s.START,s.END=start,start+6*s.STEP
    p=Path("printclock_sources")/f"BTCUSDT-aggTrades-{date}.zip"
    assert sha256(p.read_bytes()).hexdigest()==pin
    s.pilot.URL="https://api-pub.bitfinex.com/v2/trades/tBTCUSD/hist?"+urlencode(
                    dict(start=start,end=s.END-1,limit=s.pilot.LIMIT,sort=1))
    raw=s.pilot.fetch(Path("twoside_sources")/f"bitfinex-{date}T18-00-24-00Z.json",fetch)
    if not isinstance(raw,bytes): return raw
    assert len(raw)<=s.pilot.CAP
    digest=sha256(raw).hexdigest()
    try:
        rows=json.loads(raw)
        _,counts,ok=s.groups(rows)
    except (ValueError,TypeError):
        return dict(status="unqualified_format",source_sha256=digest)
    a=dict(status="received",size_bytes=len(raw),source_sha256=digest,source=s.pilot.URL,
           total=len(rows),hours=counts,domain_qualified=ok)
    if ok:
        f=[(x[1],Decimal(str(x[2]))*Decimal(str(x[3]))) for x in rows]
        b=[]
        with ZipFile(p) as z, z.open(p.stem+".csv") as stream:
            for _,price,qty,_,_,stamp,side,_ in csv.reader(line.decode("ascii") for line in stream):
                t=int(stamp)
                if t>=s.END: break
                if t>=start:
                    b.append((t,Decimal(price)*Decimal(qty)*(-1 if side.lower()=="true" else 1)))
        a.update(binance_hourly_signs={},binance_count=len(b),binance_sha256=pin)
        for k in (0,1000):
            x,y=s.sign(f,k),s.sign(b,k)
            a["binance_hourly_signs"][str(k)]=dict(aligned=s.pilot.compare(x,y),
                                                   delayed_binance=s.pilot.compare(x,y,1))
    return a

def run(out,fetch):
    s.pilot.check()
    assert s.pilot.compare([1,-1,1],[-1,1,-1],1)=={"matched":2,"same":2}
    days={}
    for date,pin in PINS.items():
        days[date]=qualify(date,pin,fetch)
        if days[date]["status"].startswith(("http_3","http_4")): break
    r=dict(protocol=PROTOCOL,days=days,trained=False,
           implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
