"""Public historical mempool chart preflight; no market price input."""
import json,re,sys,time
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlencode

PROTOCOL="62827caef4f61a6eb9ee0a3e6ffc7a6449bb4ab7"
BASE="https://johoe.jochen-hoenicke.de/queue/2/db.php"
DATES=("2016-12-01","2017-12-22","2019-06-01","2021-04-20")
CAP=65536

def bounds(sizes,fees):
    p=sum(fees)
    if not p:return None
    room=1_000_000;f=0
    for s,a in zip(reversed(sizes),reversed(fees)):
        if room==0:break
        if s>room:return (f/p,(f+a)/p)
        f+=a;room-=s
    return (f/p,f/p)

def check():
    assert bounds([10**6]*3,[5,5,20])==(2/3,2/3)
    assert bounds([10**6]*3,[10,10,10])==(1/3,1/3)
    assert bounds([10**6,2*10**6],[5,20])==(0,.8)

def parse(raw,start):
    s=raw.decode("utf-8").strip()
    z=re.fullmatch(r"call\((\[[\s\S]*\])\);?",s)
    if not z:raise ValueError("unverified format")
    data=json.loads(z[1])
    if not isinstance(data,list) or len(data)>10:raise ValueError("outside range")
    ts=[];vals=[]
    for row in data:
        if len(row)!=4 or type(row[0]) is not int or not start<=row[0]<start+600:
            raise ValueError("outside range")
        t,c,v,f=row
        if not len(c)==len(v)==len(f)==46 or any(type(a) is not int or a<0 for a in c+v+f):
            raise ValueError("unverified bands")
        if ts and ts[-1]>=t:raise ValueError("order")
        ts.append(t);vals.append(bounds(v,f))
    vals=[a for a in vals if a is not None]
    return dict(n=len(ts),width=46 if ts else None,timestamps_utc_offset_seconds=[x-start for x in ts],
        steps_seconds=[b-a for a,b in zip(ts,ts[1:])],
        bounds_min=min(v[0] for v in vals) if vals else None,
        bounds_max=max(v[1] for v in vals) if vals else None)

def get(date,cache,collect):
    t=int(datetime.fromisoformat(date+"T10:00:00+00:00").timestamp())
    p=cache/f"{date}.js";err=cache/f"{date}.error"
    try:
        if collect:
            if p.exists() or err.exists():raise RuntimeError("destination exists")
            url=BASE+"?"+urlencode({"s":t,"e":t+600,"i":1})
            req=Request(url,headers={"User-Agent":"TRAME-historical-qualification/1"})
            with urlopen(req,timeout=10) as res:
                raw=res.read(CAP+1)
                if len(raw)>CAP:raise ValueError("byte cap")
        else:
            if err.exists():return dict(error=err.read_text(),verified=False)
            raw=p.read_bytes()
        d=parse(raw,t)
        if collect:p.write_bytes(raw)
        return dict(**d,verified=True,sha256=sha256(raw).hexdigest())
    except RuntimeError:raise
    except Exception as x:
        note=type(x).__name__
        if hasattr(x,"code"):note+=":"+str(x.code)
        if collect:err.write_text(note)
        return dict(error=note,verified=False)

def run(cache,collect):
    check();cache.mkdir(parents=True,exist_ok=True)
    records={}
    for d in DATES:
        if collect and records:time.sleep(1.25)
        records[d]=get(d,cache,collect)
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      base_url=BASE,max_bytes_per_window=CAP,data=records,fit=False,prices_loaded=0)

if __name__=="__main__":
    d=run(Path(sys.argv[1]),sys.argv[2]=="fetch")
    Path(sys.argv[3]).write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
