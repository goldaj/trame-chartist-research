"""2021 second semester identity qualification building on the bounded FOOTCLOCK collector."""
import argparse
from collections import Counter
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo
from hashlib import sha256
import json
from pathlib import Path
import re
from research.s3r_d1.footclock_d1_183 import PIN, parse, checked, check, source_url, read_page

PROTOCOL="2819bcc264db6d08708cc55c51f700b44b5f30f7"
REVISION=re.compile(rb"\b(corrected|correction|revised|revision)\b",re.I)


def next_ny_day(updated,n):
    d=date.fromisoformat(updated)+timedelta(days=n)
    return datetime.combine(d,time(),ZoneInfo("America/New_York")).astimezone(timezone.utc)


def run(ep,cache,out,fetch):
    assert next_ny_day("2021-08-03",1).hour==4
    assert next_ny_day("2021-12-03",1).hour==5
    assert next_ny_day("2021-12-30",2).year==2022
    check()
    tape=parse(ep.read_bytes())
    days=[d for d in tape if d.year==2021 and d.month>=7]
    assert days and all(date(2021,7,1)<=d<=date(2021,12,31) for d in days)
    cache.mkdir(parents=True,exist_ok=True)
    records=[]
    denied=False
    for d in days:
        if denied:
            result={"status":"not_requested_after_denial"}
        else:
            body=read_page(d,cache,fetch)
            result=checked(body,d,tape[d]) if isinstance(body,bytes) else body
            if isinstance(body,bytes) and result["status"]=="matched" and REVISION.search(body):
                result["status"]="visible_revision_marker"
            denied=result["status"] in ("http_403","http_429")
        records.append(dict(as_of=d.isoformat(),url=source_url(d),**result))
    good=[date.fromisoformat(r["as_of"]) for r in records if r["status"]=="matched"]
    gaps=[(b-a).days for a,b in zip(good,good[1:])]
    summary=dict(qualification_gap_days=dict(Counter(gaps)),breaks_above_eight_days=sum(x>8 for x in gaps),protocol=PROTOCOL,upstream_sha256=PIN,qualified_from_sample=sum(r["status"]=="matched" for r in records),
                 status_counts=dict(Counter(r["status"] for r in records)),n_candidates=len(days),
                 gap_days_histogram=dict(Counter(r["gap_days"] for r in records if r["status"]=="matched")),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 binary_cached=sum(r.get("bytes",0) for r in records),trained=False,
                 historical_first_release_minute_confirmed=0,records=records)
    for lag in (1,2):
        cutoff=[next_ny_day((date.fromisoformat(r["as_of"])+timedelta(days=r["gap_days"])).isoformat(),lag)
                for r in records if r["status"]=="matched"]
        summary[f"admissible_pre2022_edit_plus_{lag}"]=sum(t.year==2021 for t in cutoff)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="records"},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,default=Path("cotfoot_sources"))
    p.add_argument("--input",type=Path,default=Path("cot_sources/cme_133741_pre2022.json"))
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.input,a.cache,a.out,a.fetch)
