"""Audit a bounded NY Fed reverse-repo operation window without market labels."""
from datetime import date,datetime,time,timezone
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

PROTOCOL="54404fc7c151b1ba53cffc63b97790e7eedf5de8"
ET=ZoneInfo("America/New_York")
START,END=date(2021,6,15),date(2021,6,21)
URL="https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2021-06-15&endDate=2021-06-21"

def row(x):
    d=date.fromisoformat(x["operationDate"])
    if not START<=d<=END: raise ValueError("outside requested range")
    if (x["operationType"],x["term"])!=("Reverse Repo","Overnight"): return None
    if x["auctionStatus"]!="Results" or x["operationMethod"]!="Fixed Rate": raise ValueError("incomplete or unexpected")
    close=datetime.combine(d,time.fromisoformat(x["closeTime"]),ET)
    later=datetime.fromisoformat(x["lastUpdated"])
    if later.tzinfo is not None or later.date()!=d: raise ValueError("unexpected update clock")
    delay=int((later.replace(tzinfo=ET)-close).total_seconds())
    sub,amt=x["totalAmtSubmitted"],x["totalAmtAccepted"]
    if (sub<amt or amt<0 or delay<0 or
            len(x["details"])!=1 or x["details"][0]["amtAccepted"]!=amt or
            x["details"][0]["amtSubmitted"]!=sub): raise ValueError("inconsistent result")
    rate=Decimal(str(x["details"][0]["percentAwardRate"]))*100
    if not rate.is_finite(): raise ValueError("missing numeric award")
    return d,close.astimezone(timezone.utc),delay,int(rate),int(amt),sub==amt

def check():
    f=dict(operationDate="2021-06-15",operationType="Repo",term="Overnight")
    assert row(f) is None
    for z in [dict(f,operationDate="2021-06-22"),dict(f,operationType="Reverse Repo",auctionStatus="Pending",operationMethod="Fixed Rate")]:
        try: row(z)
        except ValueError: pass
        else: raise AssertionError("incorrectly valid")

def main(out):
    check()
    raw=(out.parent/"private"/"body").read_bytes()
    if not 0<len(raw)<=131072: raise ValueError("budget")
    rows=json.loads(raw)["repo"]["operations"]
    assert len({x["operationId"] for x in rows})==len(rows)
    take=sorted(r for x in rows if (r:=row(x)) is not None)
    if not take or len({r[0] for r in take})!=len(take): raise ValueError("unresolved")
    a=next(r for r in take if r[0]==date(2021,6,16))
    b=next(r for r in take if r[0]==date(2021,6,17))
    d=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           body_sha256=sha256(raw).hexdigest(),body_bytes=len(raw),source=URL,total_rows=len(rows),selected_rows=len(take),
           source_has_later_counterparty_breakdowns=sum("propositions" in x for x in rows),
           close_utc=sorted({r[1].strftime("%H:%M") for r in take}),update_clock_assumed_ET=True,
           seconds_lastupdate_after_close_minmax=[min(r[2] for r in take),max(r[2] for r in take)],
           rates_bp=sorted({r[3] for r in take}),fully_accepted=sum(r[5] for r in take),
           first_rate_change_day=str(b[0]),rate_change_bp=b[3]-a[3],accepted_growth_after_rate_change=(b[4]-a[4])/a[4],
           quarter_is_not_qualified=True,fit=False)
    out.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    main(Path(sys.argv[1]))
