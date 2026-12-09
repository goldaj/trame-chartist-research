"""Synthetic release clock for a stock index observed at close, delivered later."""
import json,sys
from datetime import date,datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from research.token_grammar.equityclock_h1_909 import schedule,at

PROTOCOL="6a3f05281a74e59c9c5257f765a9cfac05a574e2"
H=timedelta(hours=1);DAY=24*H
SRC={
    "main_eod":"https://datashop.cboe.com/main-channel-end-of-day-summary",
    "main_tick":"https://datashop.cboe.com/main-channel-tick-data",
    "equity_eod":"https://datashop.cboe.com/equity-eod-summary",
    "quotes":"https://www.cboe.com/data/quotes/_spx/charts/",
    "prospectus":"https://www.sec.gov/Archives/edgar/data/886982/000095017024052041/spxdi883_final.htm",
    "french_daily":"https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/f-f_factors.html",
    "french_vintages":"https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors_archive.html",
    "fred":"https://fred.stlouisfed.org/series/SP500",
}
def following(d):
    assert schedule(d)
    for k in range(1,8):
        v=d+timedelta(days=k)
        if schedule(v):return v
    raise ValueError(d)

def row(d):
    close=schedule(d)[1]
    nominal=close+H
    dst=following(d)
    bound=at(dst,9,30)
    noon=at(dst,12)
    ceil=bound.replace(minute=0)+H
    def slots(first,last,step):
        origin=first.replace(hour=0,minute=0,second=0,microsecond=0)
        return sum(first<=origin+i*step<last for i in range(200))
    return dict(session=d.isoformat(),next_session=dst.isoformat(),nominal_gate=nominal.isoformat(),
       theoretical_subscription_bound=bound.isoformat(),earliest_hour_not_ruled_out=ceil.isoformat(),
       stress_gate_noon=noon.isoformat(),hours_early=(ceil-nominal)//H,stress_hours_early=(noon-nominal)//H,
       utc_midnights_early=slots(nominal,ceil,DAY),stress_utc_midnights_early=slots(nominal,noon,DAY))

def run(out):
    span=lambda d,n:[date.fromisoformat(d)+timedelta(days=k) for k in range(n)]
    ds=span("2020-03-13",4)+span("2021-11-05",4)+span("2021-11-22",8)
    ds+=list(map(date.fromisoformat,["2016-11-04","2016-11-07","2016-11-25"]))
    rows={d.isoformat():row(d) for d in sorted(ds) if schedule(d)}
    assert len(ds)==19 and len(rows)==12
    assert rows["2021-11-24"]["next_session"]=="2021-11-26"
    assert rows["2021-11-26"]["earliest_hour_not_ruled_out"]=="2021-11-29T15:00:00+00:00"
    assert rows["2021-11-26"]["hours_early"]==68 and rows["2021-11-26"]["utc_midnights_early"]==3
    assert rows["2021-11-05"]["hours_early"]==66
    assert all(x["stress_hours_early"]==x["hours_early"]+2 for x in rows.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      sources=SRC,prices=False,receipt_verified=False,fit=False,n_calendar_days=len(ds),sessions=rows,
      totals={k:sum(r[k] for r in rows.values())
        for k in ("hours_early","stress_hours_early","utc_midnights_early","stress_utc_midnights_early")})
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
