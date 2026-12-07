"""Reproduce the 2017–21 H.4.1 publication-date register from Fed index assets."""
import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
INDEX="https://www.federalreserve.gov/releases/h41/"
PROTOCOL="c8b6e0c9134b8a608f34a412f934247470e6a240"

def audit(folder):
    html=(folder/"index.html").read_bytes()
    raw=(folder/"releaseDates.json").read_bytes()
    assert len(html)+len(raw)<=524288 and b'getJSON("releaseDates.json"' in html
    loaded=json.loads(raw)
    dates={}
    for y in loaded:
        yr=int(y["yearValue"])
        if not 2017<=yr<=2021:continue
        assert yr not in dates
        seen=[]
        for m in y["Months"]:
            for d in m["Dates"]:
                assert d.startswith(str(yr)) and d.startswith(m["MonthValue"])
                seen.append(datetime.strptime(d,"%Y%m%d").date())
        assert len(set(seen))==len(seen) and len(seen)>=51
        dates[yr]=sorted(seen)
    assert sorted(dates)==list(range(2017,2022))
    seq=[x for yr in sorted(dates) for x in dates[yr]]
    events=[]
    for d in seq:
        events.append(dict(date=d.isoformat(),weekday=d.strftime("%a"),source=f"{INDEX}{d:%Y%m%d}/",
            first_publication_utc=None))
    gaps=[]
    for a,b in zip(seq,seq[1:]):
        if (b-a).days!=7:gaps.append([a.isoformat(),b.isoformat(),(b-a).days])
    evidence=dict(date="2021-11-26",calendar="https://www.federalreserve.gov/newsevents/2021-november.htm",
        edition=f"{INDEX}20211126/",observation_wednesday="2021-11-24")
    assert any(e["date"]==evidence["date"] and e["weekday"]=="Fri" for e in events)
    return dict(cycle="D1-349",fit=False,protocol=PROTOCOL,source=INDEX,source_data=INDEX+"releaseDates.json",
        sha256_html=sha256(html).hexdigest(),sha256_json=sha256(raw).hexdigest(),total=len(seq),
        by_year={str(k):len(v) for k,v in sorted(dates.items())},
        by_weekday=dict(Counter(e["weekday"] for e in events)), non_week_gaps=gaps,
        calendar_confirmed_example=evidence, events=events,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    print(json.dumps(audit(p.parse_args().folder),indent=2,sort_keys=True))
