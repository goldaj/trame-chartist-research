"""Small public data qualification; never emits index observations."""
from argparse import ArgumentParser
import csv, json, math
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError, URLError
from zoneinfo import ZoneInfo

PROTOCOL="af4fc8a7ac9e913d34b31761ec5235cd99a6cff7"
FRED="https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2019-03-04&coed=2019-03-15"
GLD="https://api.spdrgoldshares.com/api/v1/historical-archive?exchange=NYSE&lang=en&product=gld"
CAP=32768

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

def observe(method,url,bodyfile):
    try:
        try:
            op=build_opener(NoRedirect())
            f=op.open(Request(url,method=method,headers={"User-Agent":"TRAME-historical-research/1.0"}),timeout=12)
        except HTTPError as exc:
            f=exc
        with f:
            m=dict(status=f.code,content_type=f.headers.get("Content-Type"),content_length=f.headers.get("Content-Length"))
            if method=="GET":
                body=f.read(CAP+1)
                if len(body)<=CAP: bodyfile.write_bytes(body)
                else: m["limit_exceeded"]=True
        return m
    except (TimeoutError,URLError,OSError) as exc:
        return dict(error=type(exc).__name__)

def stamp(d):
    return datetime.combine(d,time(16),ZoneInfo("America/New_York")).astimezone(timezone.utc)

def qualify(raw):
    rows=csv.DictReader(raw.decode("utf-8-sig").splitlines())
    assert rows.fieldnames in (["observation_date","SP500"],["DATE","SP500"])
    key=rows.fieldnames[0]
    seen=[]
    for row in rows:
        day=date.fromisoformat(row[key])
        assert date(2019,3,4)<=day<=date(2019,3,15)
        if row["SP500"] in ("","."): continue
        x=float(row["SP500"])
        assert day.weekday()<5 and math.isfinite(x) and x>0
        assert not seen or seen[-1]<day
        seen.append(day)
    return dict(observations=len(seen),first=str(seen[0]) if seen else None,last=str(seen[-1]) if seen else None)

def run(root,out,replay):
    assert stamp(date(2019,3,8)).hour==21 and stamp(date(2019,3,11)).hour==20
    root.mkdir(exist_ok=True,parents=True)
    data={}
    for name,method,url in (("fred_sp500","GET",FRED),("gld_archive","HEAD",GLD)):
        mp=root/(name+".meta")
        bp=root/(name+".body")
        if not replay and not mp.exists(): mp.write_text(json.dumps(observe(method,url,bp)))
        x=data[name]=json.loads(mp.read_text())
        if bp.exists():
            raw=bp.read_bytes()
            x.update(bytes=len(raw),body_sha256=sha256(raw).hexdigest())
            if x["status"]==200:
                try: x.update(qualify(raw))
                except (ValueError,TypeError,AssertionError) as e: x["qualification_error"]=type(e).__name__
    data["ny_close_utc"]={str(d):stamp(d).isoformat() for d in (date(2019,3,8),date(2019,3,11))}
    data=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),trained=False,**data)
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    print(out.read_text())

if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    a=p.parse_args()
    run(a.private,a.out,a.replay)
