"""Audit SOFR publication-calendar proxy against four documented dates."""
from collections import Counter
from datetime import date,datetime,time
from hashlib import sha256
import json
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="e828fb2bb46b3745516731e1cdead5aafb252da6"
CACHE="f74e470802d92a89ea4557e5b1cfd1e5cf93c292e16510ac1d055366fa3b789d"
ANCHORS={"2018-04-02":"2018-04-03","2019-04-15":"2019-04-16",
         "2020-07-02":"2020-07-06","2021-04-01":"2021-04-05"}
NA={"2019-05-31","2021-08-05"}
NY=ZoneInfo("America/New_York");UTC=ZoneInfo("UTC")

def gate(d):
    return datetime.combine(d,time(15),NY).astimezone(UTC)
def check():
    assert gate(date(2021,1,1)).hour==20
    assert gate(date(2021,7,1)).hour==19
    assert gate(date(2021,3,12)).hour-gate(date(2021,3,15)).hour==1
def run():
    check()
    raw=Path("daily321/private/sofr.body").read_bytes()
    assert sha256(raw).hexdigest()==CACHE
    rows=json.loads(raw)["refRates"]
    d=sorted(date.fromisoformat(x["effectiveDate"]) for x in rows)
    assert len(set(d))==len(d)==937 and d[-1].year==2021
    assert all(x.weekday()<5 for x in d)
    bad={x["effectiveDate"] for x in rows if x["percentPercentile1"]=="NA"}
    assert bad==NA
    links=dict(zip(d,d[1:]))
    remap=lambda b:date.fromisoformat(b)
    a={k:dict(expected=v,proxy=links[remap(k)].isoformat(),
              gate_utc=gate(links[remap(k)]).isoformat()) for k,v in ANCHORS.items()}
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      cache_sha256=CACHE,rows=len(rows),last_without_proxy=d[-1].isoformat(),num_links=len(links),anchor=a,
      anchor_matches=sum(x["proxy"]==x["expected"] for x in a.values()),
      day_frequency=dict(Counter((v-k).days for k,v in links.items())),
      utc_gate_hour_counts=dict(Counter(gate(v).hour for v in links.values())),
      no_wings={k:links[remap(k)].isoformat() for k in sorted(bad)},
      weekday_counts=dict(Counter(v.weekday() for v in links.values())),
      btc_fit=False)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
