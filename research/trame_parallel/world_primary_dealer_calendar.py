"""FR2004 observation-date calendar, without any values."""
from collections import Counter
import json,urllib.request as req, datetime as dt
from hashlib import sha256
URL="https://markets.newyorkfed.org/api/pd/list/asof.json"
def scan(x):
    if isinstance(x,dict):
        if "asofdate" in x and "seriesbreak" in x:yield x["asofdate"],x["seriesbreak"]
        else:
            for v in x.values():yield from scan(v)
    elif isinstance(x,list):
        for v in x:yield from scan(v)
def build(raw):
    a=sorted((dt.date.fromisoformat(d),s) for d,s in scan(json.loads(raw)) if "2013-01-01"<=d<"2022-01-01")
    assert a and len(set(d for d,s in a))==len(a)
    out={}
    for band in sorted(set(s for d,s in a)):
        q=[d for d,s in a if s==band]
        out[band]=dict(n=len(q),start=q[0].isoformat(),end=q[-1].isoformat(),weekdays=dict(Counter(d.strftime("%A") for d in q)),atypical=[d.isoformat() for d in q if d.weekday()!=2],step_counts=dict(Counter((e-d).days for d,e in zip(q,q[1:]))))
    return dict(response_sha256=sha256(raw).hexdigest(),source=URL,bands=out)
if __name__=="__main__":
    with req.urlopen(URL,timeout=12) as res: raw=res.read(2_000_001)
    assert len(raw)<=2_000_000
    print(json.dumps(build(raw),indent=2,sort_keys=True))
