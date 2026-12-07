"""Bounded six-hour extension of TWOSIDEHOUR; no targets or fitting."""
import argparse, csv, json
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from zipfile import ZipFile
from decimal import Decimal
from research.s3r_d1 import twosidehour_d1_249 as pilot

PROTOCOL="c779f45e48f72e5a2a27aa17713e4d97261a3a0a"
START=pilot.START
STEP=pilot.HOUR
END=START+6*STEP
URL="https://api-pub.bitfinex.com/v2/trades/tBTCUSD/hist?"+urlencode(dict(start=START,end=END-1,limit=pilot.LIMIT,sort=1))

def groups(rows):
    a=[[] for _ in range(6)]
    for row in rows:
        if not (isinstance(row,list) and len(row)==4 and type(row[1]) is int and START<=row[1]<END):
            raise ValueError("execution_window")
        a[(row[1]-START)//STEP].append(row)
    if not isinstance(rows,list) or len(rows)>pilot.LIMIT:
        raise ValueError("row_limit")
    # Pilot validates per-hour order and ID; global checks test cross-hour edges too.
    counts=[pilot.analyze(xs,START+i*STEP) for i,xs in enumerate(a)]
    exact_order=[row[1] for row in rows]==sorted(row[1] for row in rows)
    unique_ids=len({r[0] for r in rows})==len(rows)
    qualified=exact_order and unique_ids and all(x['domain_qualified'] for x in counts) and len(rows)<pilot.LIMIT
    return a,counts,qualified

def sign(tape,margin):
    q=[Decimal(0)]*6
    n=[0]*6
    for t,amt in tape:
        i,d=divmod(t-START,STEP)
        if d<STEP-margin:
            q[i]+=amt
            n[i]+=1
    return [int(z>0)-int(z<0) if k else None for z,k in zip(q,n)]

def run(out,fetch):
    pilot.check()
    sample=[[i,START+i*STEP,1,1] for i in range(6)]
    assert groups(sample)[2] and not groups(sample[::-1])[2] and not groups(sample[:-1])[2]
    cache=Path("twoside_sources")
    pilot.URL=URL
    raw=pilot.fetch(cache/"bitfinex-2019-10-10T18-00-24-00Z.json",fetch)
    if isinstance(raw,bytes):
        assert len(raw)<=pilot.CAP
        try:
            rows=json.loads(raw)
            by_hour,counts,ok=groups(rows)
            before=(cache/"bitfinex-2019-10-10T18-00-19-00Z.json").read_bytes()
            first_exact=by_hour[0]==json.loads(before)
            r=dict(status="received",size_bytes=len(raw),source_sha256=sha256(raw).hexdigest(),
                   total=len(rows),hours=counts,domain_qualified=ok,first_hour_exact=first_exact,
                   overlap_sha256=sha256(before).hexdigest())
            if ok and first_exact:
                ar=[(x[1],Decimal(str(x[2]))*Decimal(str(x[3]))) for x in rows]
                p=Path("printclock_sources/BTCUSDT-aggTrades-2019-10-10.zip")
                assert sha256(p.read_bytes()).hexdigest()==pilot.BINANCE_PIN
                br=[]
                with ZipFile(p) as z, z.open(p.stem+".csv") as stream:
                    for _,price,qty,_,_,t,m,_ in csv.reader(line.decode("ascii") for line in stream):
                        t=int(t)
                        if t>=END: break
                        if t>=START:
                            br.append((t,Decimal(price)*Decimal(qty)*(-1 if m.lower()=="true" else 1)))
                r.update(binance_hourly_signs={},binance_count=len(br),binance_sha256=pilot.BINANCE_PIN)
                for k in (0,1000):
                    r["binance_hourly_signs"][str(k)]=pilot.compare(sign(ar,k),sign(br,k))
        except (ValueError,TypeError):
            r=dict(status="unqualified_format",source_sha256=sha256(raw).hexdigest())
    else: r=raw
    r.update(protocol=PROTOCOL,source=URL,trained=False,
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
