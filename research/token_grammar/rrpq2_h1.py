"""Audit 2021 Q2 ON RRP market data and preserve unresolved clocks."""
from collections import Counter
from datetime import date,datetime,time,timedelta
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
import sys
from research.token_grammar.rrpwindow_h1 import ET,row as pilot_row

PROTOCOL="8d234fee33f36ca74490f7066f9aae23f1c53561"
START,END=date(2021,4,1),date(2021,6,30)
URL="https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2021-04-01&endDate=2021-06-30"

def numeric(x):
    if isinstance(x,bool) or not isinstance(x,(int,float)): raise ValueError("not numeric")
    n=Decimal(str(x))
    if not n.is_finite() or n<0: raise ValueError("invalid number")
    return n

def clock(d,close,update):
    later=datetime.fromisoformat(update)
    if later.date()!=d or later.tzinfo is not None: return None
    t0=datetime.combine(d,time.fromisoformat(close),ET)
    difference=int((later.replace(tzinfo=ET)-t0).total_seconds())
    return difference if difference>=0 else None

def validate(x):
    day=date.fromisoformat(x["operationDate"])
    if not START<=day<=END: raise ValueError("outside requested range")
    if (x["operationType"],x["term"],x["operationMethod"],x["auctionStatus"])!=("Reverse Repo","Overnight","Fixed Rate","Results"):
        return "other",None
    if "exercise" in x.get("note","").lower(): return "exercise",None
    sub,amt=map(numeric,(x["totalAmtSubmitted"],x["totalAmtAccepted"]))
    if sub<amt or any(v!=v.to_integral_value() for v in (sub,amt)): raise ValueError("inconsistent amounts")
    d=x["details"]
    if len(d)!=1 or d[0]["amtAccepted"]!=amt or d[0]["amtSubmitted"]!=sub: raise ValueError("inconsistent details")
    rate=numeric(d[0]["percentAwardRate"])*100
    assert rate==rate.to_integral_value()
    close=x["closeTime"]
    return "ordinary",(day,close,clock(day,close,x["lastUpdated"]),int(rate),int(amt),sub==amt)

def check():
    d=date(2021,4,1)
    assert clock(d,"13:15","2021-04-02 13:15:01") is None
    assert clock(d,"13:15","2021-04-01 13:15:01")==1
    try: numeric("NaN")
    except ValueError: pass
    else: raise AssertionError("wrong number")
    try: validate({"operationDate":"2021-07-01"})
    except ValueError: pass
    else: raise AssertionError("wrong date")

def main(out):
    check()
    raw=(out.parent/"private"/"body").read_bytes()
    if not 0<len(raw)<=196608: raise ValueError("budget")
    xs=json.loads(raw)["repo"]["operations"]
    assert len({x["operationId"] for x in xs})==len(xs)
    v=[validate(x) for x in xs]
    c=Counter(k for k,_ in v)
    a=sorted(r for k,r in v if k=="ordinary")
    assert a and len(a)==len({r[0] for r in a})
    p=Path("exotic415/private/body").read_bytes()
    assert sha256(p).hexdigest()=="34d7d6ba9207dda37f2d3ea33d6021faa05f074f7562a8fcdb88788a6070d57d"
    m={r[0]:r for r in a}; overlap=0
    for px in json.loads(p)["repo"]["operations"]:
        r=pilot_row(px)
        if r is not None:
            b=m[r[0]]
            assert r[2:]==b[2:] and r[1].astimezone(ET).strftime("%H:%M")==b[1]
            overlap+=1
    dates=[d for n in range((END-START).days+1) if (d:=START+timedelta(days=n)).weekday()<5]
    byrate={}
    for rate in sorted({r[3] for r in a}):
        rows=[r for r in a if r[3]==rate]
        byrate[str(rate)]=dict(n=len(rows),median_accepted_usd=median(r[4] for r in rows),
                              first_date=str(rows[0][0]),last_date=str(rows[-1][0]))
    lag=[r[2] for r in a if r[2] is not None]
    d=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           body_sha256=sha256(raw).hexdigest(),body_bytes=len(raw),source=URL,total_rows=len(xs),row_counts=dict(c),
           identical_pilot_rows=overlap,close_local_counts=dict(Counter(r[1] for r in a)),
           weekdays_without_ordinary=[str(d) for d in dates if d not in m],
           later_update_unknown=len(a)-len(lag),
           later_update_unknown_operation_dates=[str(r[0]) for r in a if r[2] is None],update_lag_seconds=[min(lag),median(lag),max(lag)],
           all_submissions_accepted=sum(r[5] for r in a),by_rate_bp=byrate,fit=False)
    out.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    main(Path(sys.argv[1]))
