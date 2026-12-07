"""H1-304: compare two bounded public archive dates, aggregating locally."""
import argparse,csv,io,json,re
from collections import defaultdict
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import median
from urllib.error import HTTPError,URLError
from urllib.request import build_opener,Request
from zipfile import ZipFile,BadZipFile
from research.s3r_exotic.printtape_h1_300 import NoRedirect,MAX,RAW
from research.s3r_exotic.printmatch_h1_301 import candles,tape,FIELDS,HOUR,CANDLE_SHA
from research.s3r_exotic.printtape_h1_300 import analyze
PROTOCOL="cb49759e185229785ac094646223915b4d0c0685"
DATES=("2019-01-05","2019-01-16")
BASE="https://data.binance.vision/data/spot/daily/aggTrades/BTCUSDT/"

def get(url,cap):
    req=Request(url,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"identity"})
    with build_opener(NoRedirect()).open(req,timeout=15) as rs:
        assert rs.status==200 and rs.geturl()==url
        n=rs.headers.get("Content-Length")
        if n and int(n)>cap: raise ValueError("header_bound")
        b=rs.read(cap+1)
    if len(b)>cap: raise ValueError("body_bound")
    return b

def group(rows):
    a=defaultdict(list)
    for r in rows:
        t=int(r[5]); n=int(r[4])-int(r[3])+1
        a[t//HOUR].append((Decimal(r[2]),n,t%HOUR>=55*60000))
    stats=[]
    for l in a.values():
        sizes=sorted(v[0] for v in l)
        first=(len(sizes)*9)//10
        cut=sizes[first]
        count=sum(v[1] for v in l)
        stats.append([float(sum(q for q in sizes if q>=cut)/sum(sizes)),sum(v[2] for v in l)/len(l),(count-len(l))/count])
    assert len(stats)
    return dict(zip(("top_decile_threshold_volume_share","late_impression_share","extra_source_trades_share"),map(median,zip(*stats))))

def fixtures():
    assert group([["0","1","1","1","1","0","False","True"],
                  ["1","1","3","2","3",str(55*60000),"True","True"]])==dict(
                      top_decile_threshold_volume_share=.75,late_impression_share=.5,extra_source_trades_share=1/3)

def acquire(root,day,fetch):
    name=f"BTCUSDT-aggTrades-{day}.zip"
    p=root/name
    state=p.with_suffix(".status.json")
    if state.exists():
        r=json.loads(state.read_text())
        if r["status"]=="received":
            blob=p.read_bytes()
            assert len(blob)<=MAX and sha256(blob).hexdigest()==r["zip_sha256"]
            return r,blob
        return r,None
    if not fetch: raise FileNotFoundError(state)
    try:
        v=get(BASE+name+".CHECKSUM",2048)
        m=re.fullmatch(r"([0-9a-f]{64})[ \t]+\*?"+re.escape(name),v.decode("ascii").strip())
        if not m: raise ValueError("manifest_domain")
        blob=get(BASE+name,MAX)
        if sha256(blob).hexdigest()!=m[1]: raise ValueError("manifest_mismatch")
        p.write_bytes(blob)
        r=dict(status="received",zip_sha256=m[1],manifest_sha256=sha256(v).hexdigest(),zip_bytes=len(blob))
    except HTTPError as e: r,blob=dict(status=f"http_{e.code}"),None
    except (TimeoutError,URLError): r,blob=dict(status="network_error"),None
    except ValueError as e: r,blob=dict(status=str(e)),None
    state.write_text(json.dumps(r,sort_keys=True)+"\n")
    return r,blob

def process(blob,day,bar_rows):
    start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*1000)
    with ZipFile(io.BytesIO(blob)) as z:
        m=z.infolist()
        if len(m)!=1 or m[0].filename!=f"BTCUSDT-aggTrades-{day}.csv" or m[0].file_size>RAW:
            raise ValueError("zip_member_domain")
        with z.open(m[0]) as stream: raw=stream.read(RAW+1)
        if len(raw)>RAW: raise ValueError("decoded_bound")
    rows=list(csv.reader(io.StringIO(raw.decode("ascii"))))
    q=analyze(rows,start)
    a,b=tape(rows,start),candles(bar_rows,start)
    common=a.keys()&b.keys()
    q.update(hours_compared=len(common),exact_all=sum(a[t]==b[t] for t in common),decoded_bytes=len(raw),
             exact_by_field={k:sum(a[t][i]==b[t][i] for t in common) for i,k in enumerate(FIELDS)},median_hour=group(rows))
    return q

def run(out,fetch):
    fixtures()
    p=Path("crossvenue02/BTCUSDT-1h-2019-01.zip")
    assert sha256(p.read_bytes()).hexdigest()==CANDLE_SHA
    with ZipFile(p) as z, z.open(p.stem+".csv") as stream:
        bars=list(csv.reader(line.decode("ascii") for line in stream))
    cache=Path("printclock_sources");cache.mkdir(exist_ok=True)
    daily={}
    stopped=False
    for d in DATES:
        if stopped:
            daily[d]={"status":"not_requested_after_block"}
            continue
        r,b=acquire(cache,d,fetch)
        if b is not None:
            try: r.update(process(b,d,bars))
            except (BadZipFile,ValueError,ArithmeticError): r["status"]="unqualified_format"
        daily[d]=r
        stopped=r["status"].startswith(("http_3","http_4"))
    result=dict(protocol=PROTOCOL,days=daily,candle_sha256=CANDLE_SHA,trained=False,
                implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
