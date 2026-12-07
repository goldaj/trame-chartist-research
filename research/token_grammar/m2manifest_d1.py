"""Parse the source calendar behind the dated Fed H.6 links."""
import argparse,json,re
from collections import Counter
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from research.token_grammar.dealerstamp_d1 import acquire
PROTOCOL="634fbac78db01757e7c178e379f3a07c2f80ef58"
URL="https://www.federalreserve.gov/releases/h6/releaseDates.json"
CHECK={"2021-02-11","2021-02-23","2021-11-23","2021-12-28"}

def calendar(raw):
    obj=json.loads(raw)
    assert isinstance(obj,list)
    found=set()
    years=set()
    for r in obj:
        if str(r["yearValue"]) not in {"2017","2018","2019","2020","2021"}: continue
        year=int(r["yearValue"])
        assert year not in years
        years.add(year)
        for month in r["Months"]:
            for d in month["Dates"]:
                day=datetime.strptime(str(d)[:8],"%Y%m%d").date()
                assert day.year==year and day not in found
                found.add(day)
    ds=sorted(found)
    before=[d for d in ds if str(d)<"2021-02-23"]
    after=[d for d in ds if str(d)>="2021-02-23"]
    return dict(n=len(ds),by_year=dict(Counter(d.year for d in ds)),
                by_weekday_mon0=dict(Counter(d.weekday() for d in ds)),
                first=str(ds[0]) if ds else None,last=str(ds[-1]) if ds else None,
                known_editions_verified=sorted(CHECK.intersection(map(str,ds))),
                before_count=len(before),after_count=len(after),
                before_distinct_publication_months=len({(d.year,d.month) for d in before}),
                after_distinct_publication_months=len({(d.year,d.month) for d in after}),
                archive_date_links=[str(d) for d in ds])

def run(root,out,replay):
    root.mkdir(exist_ok=True,parents=True)
    mp=root/"index.meta"
    bp=root/"index.body"
    if not replay and not mp.exists(): mp.write_text(json.dumps(acquire(URL,bp,256*1024)))
    m=json.loads(mp.read_text())
    if bp.exists():
        r=bp.read_bytes()
        m.update(bytes=len(r),body_sha256=sha256(r).hexdigest())
        if m["status"]==200: m["result"]=calendar(r)
    data=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              source=URL,trained=False,**m)
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v if k!="result" else {a:b for a,b in v.items() if a!="archive_date_links"} for k,v in data.items()}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    x=p.parse_args()
    run(x.private,x.out,x.replay)
