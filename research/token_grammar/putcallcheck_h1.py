"""Private archive qualification, emitting no raw Cboe market series."""
import argparse,csv,io,json,re
from collections import Counter
from datetime import datetime,date
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
PROTOCOL="1b51011402d996d2e055bf19753d0597f8d9d309"
URL="https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/"
START=date(2017,1,1);END=date(2019,10,4)
HEADER=["DATE","CALL","PUT","TOTAL","P/C RATIO"]
SCHEMA=["equitypc","indexpc"]

def parse(raw,kind):
    rows=list(csv.reader(io.StringIO(raw.decode("utf-8-sig"))))
    assert len(raw)<=1048576 and len(rows)>3 and "Cboe" in rows[0][0]
    meta=" ".join(rows[1]).upper()
    assert re.search(r"PRODUCT:\s*"+kind+r"\b",meta) and "CBOE" in meta
    assert [s.strip().upper() for s in rows[2]]==HEADER
    items={}; prev=None
    for row in rows[3:]:
        if not any(row):continue
        if len(row)!=5:raise ValueError("unexpected row schema")
        ds,c,p,t,ratio=map(str.strip,row)
        d=datetime.strptime(ds,"%m/%d/%Y").date()
        if d in items: raise ValueError("duplicate date")
        if prev is not None and d<=prev:raise ValueError("descending date")
        prev=d
        vals=tuple(int(x.replace(",","")) for x in (c,p,t))
        r=Decimal(ratio)
        if min(vals)<0 or not r.is_finite() or r<0:raise ValueError("bad value")
        items[d]=(*vals,r)
    return items

def audit(items):
    values=[v for d,v in items.items() if START<=d<=END]
    return dict(first_observation=min(items).isoformat(),last_observation=max(items).isoformat(),
       all_rows=len(items),unique_dates=len(items),
       exploration_n=len(values),weekend_after_2017=sum(d.weekday()>=5 for d in items if START<=d<=END),
       exploration_total_mismatches=sum(c+p!=t for c,p,t,_ in values),
       exploration_ratio_mismatches=sum((abs(Decimal(p)/c-r)>Decimal(".00500001")) if c else True for c,p,_,r in values),
       exploration_dates_per_year=dict(Counter(d.year for d in items if START<=d<=END)),
       time_available_verified=False,original_vintages_verified=False)

def checks():
    b=b"Cboe notes\n, PRODUCT: EQUITY,, EXCHANGE: Cboe,\nDATE,CALL,PUT,TOTAL,P/C Ratio\n10/04/2019,100,50,150,0.50\n"
    assert audit(parse(b,"EQUITY"))["exploration_ratio_mismatches"]==0
    assert audit(parse(b.replace(b",100,50,",b",50,100,"),"EQUITY"))["exploration_ratio_mismatches"]==1
    try:parse(b+b.splitlines()[-1]+b"\n","EQUITY")
    except ValueError:pass
    else:raise AssertionError("duplicate accepted")

def run(folder):
    checks()
    out={}; days={}
    for k in SCHEMA:
        b=(folder/f"{k}.csv").read_bytes()
        p=parse(b,{"equitypc":"EQUITY","indexpc":"INDEX"}[k])
        out[k]=dict(source=URL+k+".csv",sha256=sha256(b).hexdigest(),bytes=len(b),**audit(p))
        days[k]={d for d in p if START<=d<=END}
    return dict(cycle="H1-447",fit=False,protocol=PROTOCOL,sources=out,
          common_dates_exploration=len(set.intersection(*days.values())),
          dates_only={k:len(v-days[SCHEMA[1-SCHEMA.index(k)]]) for k,v in days.items()},
          implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    print(json.dumps(run(p.parse_args().folder),indent=2,sort_keys=True))
