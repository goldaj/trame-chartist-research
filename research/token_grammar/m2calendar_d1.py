"""Enumerate dated Fed H.6 links, no monetary observations."""
import argparse,json,re
from collections import Counter
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from lxml import html
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="56718dbc8ed136c1fe9519e46a3003f613499c7c"
URL="https://www.federalreserve.gov/releases/h6/"
LINK=re.compile(r"(?:https://www\.federalreserve\.gov)?(?:/releases/h6/)?(201[7-9][0-9]{4}|202[01][0-9]{4})/(?:default\.htm)?$",re.I)

def calendar(raw):
    tree=html.fromstring(raw)
    found=set()
    for href in tree.xpath("//a/@href"):
        match=LINK.fullmatch(href)
        if match:
            found.add(datetime.strptime(match[1],"%Y%m%d").date())
    days=sorted(found)
    return dict(n=len(days),by_year=dict(Counter(d.year for d in days)),
                by_weekday_mon0=dict(Counter(d.weekday() for d in days)),
                first=str(days[0]) if days else None,last=str(days[-1]) if days else None,
                recent_jan_feb_2021={str(m):[str(d) for d in days if d.year==2021 and d.month==m][-2:] for m in (1,2)},
                archive_date_links=[str(d) for d in days])

def run(root,out,replay):
    root.mkdir(exist_ok=True,parents=True)
    mp=root/"index.meta"
    bp=root/"index.body"
    if not replay and not mp.exists(): mp.write_text(json.dumps(acquire(URL,bp,512*1024)))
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
