"""Bounded ALFRED vintage requests, reject graphs without their requested vintage."""
import csv,hashlib,io,json,urllib.parse,urllib.request
from urllib.error import URLError
BASE="https://alfred.stlouisfed.org/graph/alfredgraph.csv?"
def one(s,v):
    a,b="2020-03-06","2020-03-20"
    p=dict(id=s,cosd=a,coed=b,vintage_date=v)
    try:
        with urllib.request.urlopen(BASE+urllib.parse.urlencode(p),timeout=10) as f:d=f.read(20000)
    except (URLError,TimeoutError) as e:return dict(status="not_obtained",http=getattr(e,"code",None),reason=str(getattr(e,"reason",e)),query=p)
    c=list(csv.reader(io.StringIO(d.decode("utf-8-sig"))))
    ok=bool(c and len(c[0])==2 and v.replace("-","") in c[0][1] and all(len(r)==2 and a<=r[0]<=b for r in c[1:]))
    return dict(status="qualified" if ok else "unqualified_header_or_dates",query=p,header=c[0] if c else [],rows=c[1:] if ok else [],sha256=hashlib.sha256(d).hexdigest())
if __name__=="__main__":
    print(json.dumps([one("STLFSI","2020-03-19"),one("STLFSI2","2020-03-26")],sort_keys=True,indent=2))
