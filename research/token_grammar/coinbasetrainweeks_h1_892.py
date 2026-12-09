"""H1-892: two bounded weeks of Coinbase M1 TRAIN qualification, no fit."""
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from hashlib import sha256
import json,sys
from pathlib import Path
from threading import Event
from urllib.parse import urlencode
from urllib.error import URLError
from urllib.request import Request,urlopen
import numpy as np
from research.token_grammar.coinbaseminutepin_h1_889 import ARCH,EXCHANGE,REV,at,MAX,rest,parquet,aggregate,compare,SHA0
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="9d4fb0e2d7efa478a30063f0a8abf1c0cae8ec82"
WEEKS=("2015-07-20","2016-11-07")
MS=60
HD=3600
DAY=86400

def filenames():
    results=[]
    for d in WEEKS:
        start=at(d)
        args=urlencode(dict(start=start.isoformat(),end=(start+timedelta(days=7)).isoformat(),granularity=HD))
        results.append((d+".native.h1.json",EXCHANGE+"?"+args))
        for i in range(7):
            day=(start+timedelta(days=i)).date().isoformat()
            results.append((day+".parquet",None if day==WEEKS[0] else ARCH+day+".parquet?download=true"))
    return results

def fetch(old,root):
    root.mkdir(exist_ok=True,parents=True)
    stop=Event()
    def task(pair):
        name,url=pair
        f=root/name
        if f.exists():raise FileExistsError(f)
        if stop.is_set():return name,dict(error="stopped-after-429")
        if url is None:
            b=(old/name).read_bytes()
            assert sha256(b).hexdigest()==SHA0
        else:
            try:
                with urlopen(Request(url,headers={"User-Agent":"TRAME-research source qualification"}),timeout=7) as h:
                    b=h.read(MAX+1)
                    if len(b)>MAX:raise ValueError("cap")
            except (URLError,TimeoutError,ValueError) as e:
                if getattr(e,"code",None)==429:stop.set()
                return name,dict(error=type(e).__name__,http=getattr(e,"code",None))
        f.write_bytes(b)
        return name,dict(bytes=len(b),sha256=sha256(b).hexdigest(),copied=url is None)
    with ThreadPoolExecutor(max_workers=2) as pool:
        stats=dict(pool.map(task,filenames()))
    (root/"attempts.json").write_text(json.dumps(stats,sort_keys=True,indent=2)+"\n")

def audit(root,out):
    project=Path(".");f=project/"input"
    m1pins=tr.validate_minute_sources(f,project/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",f,MS);ht,hx=read("H1",f,HD)
    attempts=json.loads((root/"attempts.json").read_text())
    answers={}
    def pin(p):
        z=p.read_bytes()
        assert len(z)<=MAX and sha256(z).hexdigest()==attempts[p.name]["sha256"]
    for d in WEEKS:
        origin=at(d);lo=int(origin.timestamp());hi=lo+7*DAY
        aa={};info={}
        for i in range(7):
            a=lo+i*DAY;b=a+DAY
            day=(origin+timedelta(days=i)).date().isoformat()
            p=root/(day+".parquet")
            if not p.exists():info[day]={"missing":True};continue
            pin(p)
            bars,meta,types=parquet(p,a,b)
            if meta["outside"] or meta["idempotent_duplicates"] or len(bars)>1440 or (aa.keys()&bars.keys()):
                info[day]={"rejected":True,"parquet_metadata":meta};continue
            aa.update(bars)
            info[day]={"minutes":len(bars),"parquet_metadata":meta,"schema":types}
        alt={int(t)-MS for t in mt[(mt>lo)&(mt<=hi)&(mx[:,4]>0)]}
        alt_hours={int(t)-HD for t in ht[(ht>lo)&(ht<=hi)&(hx[:,4]>0)]}
        bb={};details={}
        p=root/(d+".native.h1.json")
        if p.exists():
            pin(p);bb,details=rest(p,lo,hi,HD,300)
        origin0=[k for k in range(lo+HD,hi,HD) if k-HD in bb and k in bb]
        origin_both=[k for k in origin0 if k-HD in alt_hours and k in alt_hours]
        cover=lambda src,k,n:all(t in src for t in range(k-n*MS,k,MS))
        # Equal clocks, no use of closes in assessing overlap.
        cov={str(n):[sum(cover(aa,k,n) for k in origin_both),sum(cover(alt,k,n) for k in origin_both),
                    sum(cover(aa,k,n) and cover(alt,k,n) for k in origin_both)] for n in (5,30)}
        qa=aggregate(aa,lo,hi,HD)
        answers[d]=dict(days=info,minute_rows=len(aa),possible_minutes=7*1440,
            fully_traded_days=sum(z.get("minutes")==1440 for z in info.values()),
            aggregate_h1=compare(qa,bb,1e-7,1e-9),native_metadata=details,native_origin_count=len(origin0),
            common_native_origin_count=len(origin_both),coverage_c_both_venues=cov,
            complete_straddles={str(i):cover(aa,lo+i*DAY+1800,60) for i in range(1,7)})
    out.write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      attempts=attempts,revision=REV,bitstamp_minute_pins=m1pins,bitstamp_h1_sha256=tr.SOURCE,
      weeks=answers,budget_guard_no_retry=True,trained=False),sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    if sys.argv[1]=="fetch":fetch(*map(Path,sys.argv[2:4]))
    else:audit(*map(Path,sys.argv[2:4]))
