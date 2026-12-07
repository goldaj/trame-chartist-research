"""2019 second semester identity qualification building on the bounded FOOTCLOCK collector."""
import argparse
from collections import Counter
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
from research.s3r_d1.footclock_d1_183 import PIN, parse, checked, check, source_url, read_page

PROTOCOL="dba04a55e32b4ded502e28534448bc45e5cad213"
REVISION=re.compile(rb"\b(corrected|correction|revised|revision)\b",re.I)


def run(ep,cache,out,fetch):
    check()
    tape=parse(ep.read_bytes())
    days=[d for d in tape if d.year==2019 and d.month>=7]
    assert len(days)==27 and days[0]==date(2019,7,2) and days[-1]==date(2019,12,31)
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
