"""Audit NY Fed Q4 2021 ON RRP regular sessions and calendar metadata."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo

SOURCE="https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2021-10-01&endDate=2021-12-31"
HOLIDAY="https://www.newyorkfed.org/markets/opolicy/operating_policy_211210a"
YEAR_END="https://resources.newyorkfed.org/medialibrary/media/markets/omo/omo2021-pdf.pdf#page=43"

def audit(path):
    body=path.read_bytes()
    if len(body)>196608:
        raise ValueError("archive size cap")
    rows=json.loads(body)["repo"]["operations"]
    ordinary={}
    counts=Counter()
    clocks=Counter()
    rates=Counter()
    terms=Counter()
    unusual={}
    end_updates=[]
    discrepancies=[]
    tz=ZoneInfo("America/New_York")
    start,end=map(date.fromisoformat,("2021-10-01","2021-12-31"))
    for r in rows:
        day=date.fromisoformat(r["operationDate"])
        if not start<=day<=end:
            raise ValueError(day)
        candidate=r["operationType"]=="Reverse Repo" and r["term"]=="Overnight"
        counts["exercise" if candidate and r.get("note") else "ordinary" if candidate else "other"]+=1
        if not candidate or r.get("note"):
            continue
        if day in ordinary or r["auctionStatus"]!="Results":
            raise ValueError(day)
        close=datetime.fromisoformat(r["operationDate"]+" "+r["closeTime"])
        utc=close.replace(tzinfo=tz).astimezone(timezone.utc).strftime("%H:%M")
        clocks[f"{r['closeTime']} ET / {utc} UTC"]+=1
        rates[str(round(r["details"][0]["percentAwardRate"]*100))]+=1
        term=(date.fromisoformat(r["maturityDate"])-date.fromisoformat(r["settlementDate"])).days
        terms[str(term)]+=1
        if term!=r["termCalenderDays"] or r["totalAmtSubmitted"]!=r["totalAmtAccepted"] or sum(x["amtAccepted"] for x in r["details"])!=r["totalAmtAccepted"]:
            discrepancies.append(day.isoformat())
        updated=datetime.fromisoformat(r["lastUpdated"])
        if updated.date()!=day or updated<close:
            end_updates.append([day.isoformat(),r["lastUpdated"]])
        if r["closeTime"]!="13:15" or term>=4:
            unusual[day.isoformat()]=dict(close_et=r["closeTime"],close_utc=utc,maturity=r["maturityDate"])
        ordinary[day]=r["totalAmtAccepted"]
    months={}
    for month in (10,11,12):
        last=max(d for d in ordinary if d.month==month)
        months[last.isoformat()]=ordinary[last]
    normal=median(v for d,v in ordinary.items() if d!=end)
    all_days=[start+timedelta(days=i) for i in range((end-start).days+1)]
    return dict(cycle="H1-425",fit=False,source=SOURCE,holiday_notice=HOLIDAY,annual_report=YEAR_END,
        source_bytes=len(body),source_sha256=sha256(body).hexdigest(),
        script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),row_counts=dict(counts),
        last_operating_days=months,term_days=dict(terms),award_bp=dict(rates),clocks=dict(clocks),
        last_update_suspect=end_updates,metrics_disagreements=discrepancies,unusual=unusual,
        year_end_to_other_median=ordinary[end]/normal,non_year_end_median=normal,
        missing_weekdays=[d.isoformat() for d in all_days if d.weekday()<5 and d not in ordinary])
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("body",type=Path)
    print(json.dumps(audit(p.parse_args().body),indent=2,sort_keys=True))
