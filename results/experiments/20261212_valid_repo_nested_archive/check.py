from urllib.request import urlopen
from urllib.parse import urlencode
from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
from datetime import date,time,datetime
from zoneinfo import ZoneInfo
from concurrent.futures import ThreadPoolExecutor
import json,sys
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
kinds=("tgcr","bgcr","sofr")
def collect(k):
    u=f"https://markets.newyorkfed.org/api/rates/secured/{k}/search.json?"+urlencode({"startDate":"2018-04-02","endDate":"2021-12-30"})
    fp=out/(k+".json")
    if fp.is_file():
        raw=fp.read_bytes()
    else:
        with urlopen(u,timeout=10) as f:
            assert f.geturl()==u
            raw=f.read(800001)
    assert len(raw)<=800000
    (out/(k+".json")).write_bytes(raw)
    rows=json.loads(raw,parse_float=D)["refRates"]
    assert all(r["type"].lower()==k for r in rows)
    panel={x["effectiveDate"]:x for x in rows}
    assert len(rows)==len(panel) and len(rows)>900 and min(panel)=="2018-04-02" and max(panel)=="2021-12-30"
    return panel,sha256(raw).hexdigest()
with ThreadPoolExecutor(max_workers=2) as pool:
    x=dict(zip(kinds,pool.map(collect,kinds)))
from collections import Counter
days=sorted(set.intersection(*(set(p) for p,h in x.values())))
all_days=set.union(*(set(p) for p,h in x.values()))
assert all("2018-04-02"<=day<="2021-12-30" for day in all_days)
print(json.dumps({k:{"sha":h,"rows":len(p),"revisions":dict(Counter(str(row.get("revisionIndicator") or "-") for row in p.values()))} for k,(p,h) in x.items()}))
counts=Counter()
last=None
gaps=Counter()
year={}
for day in days:
    ds=[x[k][0][day] for k in kinds]
    target=year.setdefault(day[:4],Counter())
    for acc in (counts,target):acc["days"]+=1
    valid=True
    for k,r in zip(kinds,ds):
        qs=[r[f"percentPercentile{i}"] for i in [1,25]]+[r["percentRate"]]+[r[f"percentPercentile{i}"] for i in [75,99]]
        if any(not isinstance(v,(D,int)) for v in qs) or qs!=sorted(qs):
            counts["incomplete_"+k]+=1; valid=False
    if not valid:
        counts["invalid_any"]+=1
        print("quarantine", day, [k for k,r in zip(kinds,ds) if any(not isinstance(r[f"percentPercentile{i}"],(D,int)) for i in [1,25,75,99])])
        continue
    m=[r["percentRate"] for r in ds]; q=[r["percentPercentile99"] for r in ds]
    mono=q==sorted(q)
    if not mono:counts["tail_inversion"]+=1
    if len(set(m))==1:
        counts["same_median"]+=1
        if len(set(q))>1:
            counts["diff_tail_given_same"]+=1
            target["diff_tail_given_same"]+=1
            if mono:
                a=q[1]-q[0];b=q[2]-q[1]
                typ="A" if a>b else "B" if a<b else "tie"
                counts[typ]+=1;target[typ]+=1
    if last:
        gaps[(date.fromisoformat(day)-date.fromisoformat(last)).days]+=1
    last=day
print(json.dumps(dict(common=len(days),noncommon=len(all_days)-len(days),counts=counts,gaps=gaps,year=year),sort_keys=True))
