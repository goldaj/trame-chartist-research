"""D1-249: compare relative execution signs across a matched hour."""
import argparse,json
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from urllib.parse import urlencode
import math,csv
from zipfile import ZipFile
from decimal import Decimal
from research.s3r_exotic.shelf_h1_274 import NoRedirect
PROTOCOL="6eff677f1df0355ec72a6055172a65994f4e4476"
START=int(datetime(2019,10,10,18,tzinfo=timezone.utc).timestamp()*1000)
LIMIT=10000
HOUR=3600000
BINANCE_PIN="ba3005eafae1fddf577eb0ba52944405b0ec9b6bf09bc7a8171049390b57d27d"
MIN_PIN="6e510023db7265c69d171e8721bf000d066c05015529e9bdec63a46b0b0dbac2"
CAP=2**20
URL="https://api-pub.bitfinex.com/v2/trades/tBTCUSD/hist?"+urlencode(dict(start=START,end=START+HOUR-1,limit=LIMIT,sort=1))

def analyze(rows,start):
    if not isinstance(rows,list) or len(rows)>LIMIT: raise ValueError("invalid_top_level")
    counts=Counter()
    seen=set()
    prev=None
    for row in rows:
        if not (isinstance(row,list) and len(row)==4): raise ValueError("row_schema")
        i,t,a,p=row
        if not (type(i) is int and i>=0 and type(t) is int and start<=t<start+HOUR and
                type(a) in (int,float) and math.isfinite(a) and a!=0 and
                type(p) in (int,float) and math.isfinite(p) and p>0):
            raise ValueError("row_domain")
        counts["trades"]+=1
        counts["buy_sign" if a>0 else "sell_sign"]+=1
        counts["id_duplicates"]+=int(i in seen)
        if prev is not None:
            counts["time_ties"]+=int(t==prev)
            counts["time_inversions"]+=int(t<prev)
        seen.add(i);prev=t
    return dict(counts=dict(counts),truncated_possible=len(rows)==LIMIT,
      domain_qualified=bool(rows) and len(rows)<LIMIT and counts["id_duplicates"]==counts["time_inversions"]==0)

def check():
    a=analyze([[17,0,-1.,10.],[18,10,2.,10.],[19,10,2.,11.]],0)
    assert a["domain_qualified"] and a["counts"]["buy_sign"]==2 and a["counts"]["time_ties"]==1
    assert not analyze([[17,2,1.,10.],[17,0,-1.,10.]],0)["domain_qualified"]
    try: analyze([[17,HOUR,1.,10.]],0)
    except ValueError: pass
    else: raise AssertionError("out-of-slice trade")

def fetch(p,flag):
    st=p.with_suffix(".status.json")
    if p.exists(): return p.read_bytes()
    if st.exists(): return json.loads(st.read_text())
    if not flag: raise FileNotFoundError(p)
    try:
        req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"identity"})
        with build_opener(NoRedirect()).open(req,timeout=12) as res:
            assert res.status==200 and res.geturl()==URL
            blob=res.read(CAP+1)
        if len(blob)>CAP: raise ValueError("payload_cap")
        p.write_bytes(blob)
        return blob
    except HTTPError as e: err={"status":f"http_{e.code}"}
    except (TimeoutError,URLError): err={"status":"network_error"}
    except ValueError as e: err={"status":str(e)}
    st.write_text(json.dumps(err,sort_keys=True)+"\n")
    return err

def bucket(rows,margin):
    net=[Decimal(0)]*6
    vol=[Decimal(0)]*6
    for t,s,q in rows:
        k,d=divmod(t-START,600000)
        assert 0<=k<6 and q>0
        if d>=600000-margin: continue
        net[k]+=s*q
        vol[k]+=q
    return [None if v==0 else (int(z>0)-int(z<0)) for z,v in zip(net,vol)]

def compare(a,b,lag=0):
    q=[(x,y) for x,y in zip(a[lag:],b[:len(b)-lag]) if x is not None and y is not None]
    return dict(matched=len(q),same=sum(x==y for x,y in q))

def paired(btc,cache):
    one=(cache/"bitfinex-2019-10-10T18-00Z.json").read_bytes()
    assert sha256(one).hexdigest()==MIN_PIN
    minute_rows=[r for r in btc if r[1]<START+60000]
    first_minute_exact=minute_rows==json.loads(one)
    a=[(t,1 if q>0 else -1,abs(Decimal(str(q)))*Decimal(str(p))) for _,t,q,p in btc]
    path=Path("printclock_sources/BTCUSDT-aggTrades-2019-10-10.zip")
    assert sha256(path.read_bytes()).hexdigest()==BINANCE_PIN
    tape=[]
    with ZipFile(path) as z, z.open(path.stem+".csv") as stream:
        for i,p,q,lo,hi,t,m,b in csv.reader(line.decode("ascii") for line in stream):
            t=int(t)
            if t>=START+HOUR: break
            if t>=START: tape.append((t,1 if m.lower()=="false" else -1,Decimal(p)*Decimal(q)))
    aa,bb=bucket(a,0),bucket(tape,0)
    a1,b1=bucket(a,1000),bucket(tape,1000)
    return dict(first_minute_exact=first_minute_exact,first_minute_count=len(minute_rows),binance_hour_count=len(tape),
                binance_sha256=BINANCE_PIN,simultaneous=compare(aa,bb),minus_last_second=compare(a1,b1),
                lag_binance_one_bucket=compare(aa,bb,1),bitfinex_cut_sensitivity=compare(aa,a1),
                binance_cut_sensitivity=compare(bb,b1))

def run(out,flag):
    check()
    cache=Path("twoside_sources")
    cache.mkdir(exist_ok=True)
    b=fetch(cache/"bitfinex-2019-10-10T18-00-19-00Z.json",flag)
    if isinstance(b,bytes):
        assert len(b)<=CAP
        try:
            rows=json.loads(b)
            r=analyze(rows,START)
            if r["domain_qualified"]: r["matched"]=paired(rows,cache)
            r.update(status="received",size_bytes=len(b),source_sha256=sha256(b).hexdigest())
        except (ValueError,TypeError):
            r=dict(status="unqualified_format",source_sha256=sha256(b).hexdigest())
    else: r=b
    r.update(protocol=PROTOCOL,source=URL,trained=False,
             implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
