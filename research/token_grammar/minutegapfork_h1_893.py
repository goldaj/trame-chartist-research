"""H1-893: bounded native cross-check and explicit dead/absent minute distinction."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
import json,sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.error import URLError
from urllib.request import Request,urlopen
import numpy as np
from research.token_grammar.coinbaseminutepin_h1_889 import EXCHANGE,REV,at,MAX,rest,parquet,aggregate,compare,SHA0
from research.token_grammar.coinbasetrainweeks_h1_892 import WEEKS,MS,HD,DAY
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="2ee49520b26d90d3cf691b09ba1c0242d0f74cee"

def load(root,d):
    attempts=json.loads((root/"attempts.json").read_text())
    origin=at(d);lo=int(origin.timestamp());hi=lo+7*DAY
    def pin(p):
        z=p.read_bytes()
        assert len(z)<=MAX and sha256(z).hexdigest()==attempts[p.name]["sha256"]
    p=root/(d+".native.h1.json")
    pin(p);hh,_=rest(p,lo,hi,HD,300)
    a={}
    for i in range(7):
        dt=(origin+timedelta(days=i)).date().isoformat()
        f=root/(dt+".parquet")
        pin(f);m,meta,_types=parquet(f,lo+i*DAY,lo+(i+1)*DAY)
        assert not meta["outside"] and not meta["idempotent_duplicates"] and not (m.keys()&a.keys())
        a.update(m)
    return a,hh,lo,hi

def mismatch(a,h,lo,hi):
    compiled=aggregate(a,lo,hi,HD)
    bad=[t for t in (compiled.keys()&h.keys()) if min(compare({t:compiled[t]},{t:h[t]},1e-7,1e-9)["field_agreements"])!=1]
    assert bad
    return min(bad),len(bad),len(compiled.keys()-h.keys())

def fetch(old,new):
    new.mkdir(exist_ok=True,parents=True)
    hh,n,x=mismatch(*load(old,WEEKS[0]))
    date=datetime.fromtimestamp(hh,timezone.utc)
    url=EXCHANGE+"?"+urlencode(dict(start=(date-timedelta(minutes=30)).isoformat(),
                                   end=(date+timedelta(minutes=90)).isoformat(),granularity=60))
    f=new/"minutes.json"
    assert not f.exists() and not (new/"attempt.json").exists()
    try:
        with urlopen(Request(url,headers={"User-Agent":"TRAME-research source qualification"}),timeout=10) as r:
            raw=r.read(MAX+1)
            if len(raw)>MAX:raise ValueError("cap")
        f.write_bytes(raw)
        meta=dict(bytes=len(raw),sha256=sha256(raw).hexdigest())
    except (URLError,TimeoutError,ValueError) as e:
        meta=dict(error=type(e).__name__,http=getattr(e,"code",None))
    (new/"attempt.json").write_text(json.dumps(dict(hour=hh,request=meta),sort_keys=True,indent=2)+"\n")

def runs(flags):
    out=0;z=0
    for ok in flags:
        z=0 if ok else z+1
        out=max(out,z)
    return out

def audit(old,new,out):
    inputs=Path("input");r=Path(".")
    pins=tr.validate_minute_sources(inputs,r/"input-manifest.json")
    assert sha256(tr.files(inputs,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",inputs,MS);ht,hx=read("H1",inputs,HD)
    details={};cross=None
    for d in WEEKS:
        a,h,lo,hi=load(old,d)
        native={int(t)-HD for t in ht[(ht>lo)&(ht<=hi)&(hx[:,4]>0)]}
        g=(mt>lo)&(mt<=hi)
        alt={int(t)-MS:bool(v>0) for t,v in zip(mt[g],mx[g,4])}
        base=[k for k in range(lo+HD,hi,HD) if k-HD in h and k in h and k-HD in native and k in native]
        row={}
        for n,b in ((5,4),(30,24)):
            book=[]
            for k in base:
                grid=range(k-n*MS,k,MS)
                aa=[x in a for x in grid]
                bb=[alt.get(x,False) for x in grid]
                cc=[x in alt for x in grid]
                accept=lambda z:sum(z)>=b and z[-1] and runs(z)<=3
                book.append([all(aa) and all(bb),accept(aa) and accept(bb),
                  accept(aa) and accept(bb) and all(cc),sum(cc)-sum(bb),n-sum(cc),n-sum(aa)])
            row[str(n)]=dict(zip(("strict","tolerant","tolerant_no_bitstamp_missing","bitstamp_zeros",
                                  "bitstamp_missing","coinbase_unqualified_absent"),map(int,np.asarray(book).sum(0))))
        details[d]=dict(origins=len(base),cohorts=row)
        if d==WEEKS[0]:
            k,x,y=mismatch(a,h,lo,hi)
            status=json.loads((new/"attempt.json").read_text())
            assert status["hour"]==k
            ka={m:v for m,v in a.items() if k<=m<k+HD}
            z=aggregate(ka,k,k+HD,HD)
            cross=dict(old_hour=datetime.fromtimestamp(k,timezone.utc).isoformat(),old_mismatch_count=x,
                        old_hour_not_in_native_count=y,attempt=status["request"],
                        mirror_vs_h1=compare(z,{k:h[k]},1e-7,1e-9))
            p=new/"minutes.json"
            if p.exists():
                assert sha256(p.read_bytes()).hexdigest()==status["request"]["sha256"]
                mm,note=rest(p,k,k+HD,MS,300)
                cross["mirror_vs_native_m1"]=compare(ka,mm)
                cross["native_meta_at_hour"]=note
                cross["native_m1_covers_boundaries"]=k in mm and k+HD-MS in mm
                if cross["native_m1_covers_boundaries"]:
                    ss=[mm[n] for n in sorted(mm)]
                    import math
                    b=[ss[0][0],max(v[1] for v in ss),min(v[2] for v in ss),ss[-1][3],math.fsum(v[4] for v in ss)]
                    cross["native_m1_rollup_vs_h1"]=compare({k:b},{k:h[k]},1e-7,1e-9)
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,bitstamp_h1_sha256=tr.SOURCE,revision=REV,details=details,discordance=cross,trained=False,
      gap_counts_are_minute_slots_not_independent_market_labels=True)
    out.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    if sys.argv[1]=="fetch":fetch(*map(Path,sys.argv[2:4]))
    else:audit(*map(Path,sys.argv[2:5]))
