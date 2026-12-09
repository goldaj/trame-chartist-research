"""Crosswalk Japan USD swaps to official March 21 timetable and fiscal 2019 table."""
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from hashlib import sha256
from pathlib import Path
import json
import sys
PROTOCOL="e50026482fa64894758cd0c656d9182fa1abf28a"
SHA="23ed0a1349ba53a494ed2d992a42c9f77ed93ae521c7ae736417aecbce850089"
# Day of auction, term, USD million (Box Chart 5), settlement, maturity (March 21 timetable).
CROSS_SHA="a725eaa4a7ffe7ff2139123f48801134a7efea889320cdaf8386277a601e6b71"
JST=ZoneInfo("Asia/Tokyo")
UTC=timezone.utc

def audit(file):
    b=Path(file).read_bytes()
    assert len(b)==2842 and sha256(b).hexdigest()==SHA
    rows=json.loads(b)["fxSwaps"]["operations"]
    assert len(rows)==9 and all(x["counterparty"]=="Bank of Japan" for x in rows)
    refs=sorted((date.fromisoformat(r["tradeDate"]).day,r["termInDays"],r["amount"]//1_000_000,
                 r["settlementDate"],r["maturityDate"]) for r in rows)
    assert sha256(json.dumps(refs,separators=(",",":")).encode()).hexdigest()==CROSS_SHA
    totals={};long=0;delays=[]
    for r in rows:
        day=r["tradeDate"]; term=r["termInDays"];value=r["amount"]
        s,m=r["settlementDate"],r["maturityDate"]
        assert r["operationType"]=="U.S. Dollar Liquidity Swap" and r["currency"]=="USD"
        assert value%1_000_000==0 and (date.fromisoformat(m)-date.fromisoformat(s)).days==term
        assert r["lastUpdated"]==day+" 09:00:00"
        delays.append((date.fromisoformat(s)-date.fromisoformat(day)).days)
        totals[day]=totals.get(day,0)+value
        if term==84:long+=value
    t=datetime(2020,3,23,11,45,tzinfo=JST).astimezone(UTC)
    first=(t+timedelta(hours=1)).replace(minute=0,second=0)+timedelta(hours=1)
    assert t.hour==2 and t.minute==45 and first.hour==4
    return dict(response_sha256=SHA,protocol=PROTOCOL,trade_days=len(totals),n_verified=len(rows),public_crosswalk_sha256=CROSS_SHA,
      amounts_exact_matches=len(rows),calendar_exact_matches=len(rows),first_public_timestamps_confirmed=0,
      long_share=long/sum(totals.values()),settlement_lag_calendar_days=sorted(set(delays)),
      nominal_boj_result_utc=t.strftime("%H:%M"),hypothetical_one_hour_margin_first_origin_utc=first.strftime("%H:%M"),
      long_vs_short_amount_by_day={str(d):next((v for a,b,v,_,_ in refs if a==d and b==84),0)*1_000_000/totals[date(2020,3,d).isoformat()] for d in (24,31)})

if __name__=="__main__":
    print(json.dumps(audit(sys.argv[1]),sort_keys=True,indent=2))
