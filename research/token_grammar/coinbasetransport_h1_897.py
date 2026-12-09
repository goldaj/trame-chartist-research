"""H1-897: diagnostic port of a candle geometry certificate, no fit."""
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from hashlib import sha256
import json,sys
from pathlib import Path
from threading import Event
from urllib.error import URLError
from urllib.request import Request,urlopen
import numpy as np
from research.token_grammar.coinbaseminutepin_h1_889 import ARCH,REV,at,MAX,rest,parquet,aggregate,compare
from research.token_grammar.coinbaseminutecrosscheck_h1_890 import OLD_19
from research.token_grammar.minutegapfork_h1_893 import runs
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="ac8ef31b699e896eb33dfd6ef2bd889bbb28a203"
WEEKS=("2019-04-08","2021-02-08")
KNOWN={"2019-04-10":OLD_19,"2021-02-10":"ad30cf212dfc638e21afac95298b347554b89a5601729b96a0dfbe1594239816"}

def days(d):
    t=at(d)
    return [(t+timedelta(days=x)).date().isoformat() for x in range(7)]

def fetch(root):
    root.mkdir(exist_ok=True,parents=True); stop=Event()
    def task(d):
        f=root/(d+".parquet")
        assert not f.exists()
        if stop.is_set():return d,dict(error="stopped-after-429")
        if d in KNOWN:
            cache="coinbaseminutepin889" if d.startswith("2019") else "coinbaseminutecrosscheck890"
            x=Path("experiments-local")/cache/"source"/f.name
            raw=x.read_bytes();assert sha256(raw).hexdigest()==KNOWN[d]
        else:
            try:
                with urlopen(Request(ARCH+f.name+"?download=true",headers={"User-Agent":"TRAME-research source qualification"}),timeout=7) as h:
                    raw=h.read(MAX+1)
                    if len(raw)>MAX:raise ValueError("cap")
            except (URLError,TimeoutError,ValueError) as e:
                if getattr(e,"code",None)==429:stop.set()
                return d,dict(error=type(e).__name__,http=getattr(e,"code",None))
        f.write_bytes(raw)
        return d,dict(bytes=len(raw),sha256=sha256(raw).hexdigest(),copied=d in KNOWN)
    with ThreadPoolExecutor(max_workers=2) as pool:
        stats=dict(pool.map(task,[v for d in WEEKS for v in days(d)]))
    (root/"attempts.json").write_text(json.dumps(stats,sort_keys=True,indent=2)+"\n")

def glyph(b,w,known,adverse):
    bp=wp=miss=0
    for j in range(len(b)):
        if not known[j]:miss+=1
        else:bp+=b[j];wp+=w[j]
        gap=abs(abs(bp)-abs(wp))
        if gap>len(b)-j-1+adverse*miss+1e-12:
            c=0 if abs(bp)>abs(wp) else 2
            q=bp if c==0 else wp
            return c+int(q>0),j+1
    return None

def geometry(src,grid,uncertain):
    b=[];w=[];known=[]
    for t in grid:
        x=src.get(t);known.append(x is not None)
        if x is None or x[-1]==0 or x[1]==x[2]:
            b.append(0.);w.append(0.);continue
        o,h,l,c,v=x
        b.append((c-o)/(h-l));w.append((min(o,c)-l-(h-max(o,c)))/(h-l))
    return glyph(b,w,known,uncertain)

def check():
    assert glyph([1,1,-1,0],[0,0,0,0],[True,True,True,False],True) is None
    assert glyph([1,1,-1,0],[0,0,0,0],[True,True,True,False],False)==(1,4)
    assert glyph([1,1,1,0],[0,0,0,0],[True,True,True,False],True)==(1,3)

def audit(root,out):
    check();f=Path("input");r=Path(".")
    pins=tr.validate_minute_sources(f,r/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",f,60);ht,hx=read("H1",f,3600)
    hh={};analysis=Path("crossvenue03/analysis/metrics.json")
    old=json.loads(analysis.read_text())["weeks"]
    attempts=json.loads((root/"attempts.json").read_text())
    for d in WEEKS:
        lo=int(at(d).timestamp());hi=lo+7*86400
        a={};ok_days=[]
        for day in days(d):
            q=root/(day+".parquet")
            if not q.exists():continue
            u=int(at(day).timestamp());raw=q.read_bytes()
            assert sha256(raw).hexdigest()==attempts[day]["sha256"]
            b,meta,_=parquet(q,u,u+86400)
            if meta["outside"] or meta["idempotent_duplicates"]:continue
            assert not (a.keys()&b.keys())
            a.update(b);ok_days.append(day)
        p=Path("crossvenue03")/("coinbase_"+d[:7]+".json")
        pin=sha256(p.read_bytes()).hexdigest()
        assert pin==old[d[:7]]["sha256"]
        c,_=rest(p,lo,hi,3600,300)
        b0=(mt>lo)&(mt<=hi)
        bs={int(k)-60:tuple(t) for k,t in zip(mt[b0],mx[b0])}
        v=(ht>lo)&(ht<=hi)&(hx[:,4]>0)
        bs1=set(int(x)-3600 for x in ht[v])
        hourly=aggregate(a,lo,hi,3600)
        bad={k for k in hourly.keys()&c.keys() if min(compare({k:hourly[k]},{k:c[k]},1e-7,1e-9)["field_agreements"])!=1}
        base=[k for k in range(lo+3600,hi,3600) if k-3600 in c and k in c and k-3600 in bs1 and k in bs1]
        stage={"strict":[],"tolerant":[]}
        for k in base:
            if k-3600 in bad or k in bad:continue
            if (at(d)+timedelta(seconds=k-lo-60)).date().isoformat() not in ok_days:continue
            grid=list(range(k-1800,k,60))
            f1=[q in a for q in grid];f2=[q in bs and bs[q][-1]>0 for q in grid]
            eligible=lambda f:sum(f)>=24 and f[-1] and runs(f)<=3
            if not (eligible(f1) and eligible(f2) and all(q in bs for q in grid)):continue
            ch=geometry(a,grid,True);na=geometry(a,grid,False);sh=geometry(bs,grid,True)
            stage["tolerant"].append((ch,na,sh))
            if all(f1) and all(f2):stage["strict"].append((ch,na,sh))
        end={}
        for name,rows in stage.items():
            shared=[(x,z) for x,y,z in rows if x is not None and z is not None]
            end[name]=dict(n=len(rows),coinbase_certified=sum(x is not None for x,y,z in rows),
               naive_coinbase_certified=sum(y is not None for x,y,z in rows),
               bitstamp_certified=sum(z is not None for x,y,z in rows),both=len(shared),
               same_class=sum(x[0]==z[0] for x,z in shared),
               median_absolute_minute_age_delta=float(np.median([abs(x[1]-z[1]) for x,z in shared])) if shared else None)
        hh[d]=dict(native_origins=len(base),old_coinbase_h1_sha256=pin,full_h1=compare(hourly,c,1e-7,1e-9),
                   hours_discordant=len(bad),mirror_days=len(ok_days),mirror_positive_rows=len(a),scope=end)
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,bitstamp_h1_sha256=tr.SOURCE,revision=REV,weeks=hh,attempts=attempts,trained=False)
    out.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    if sys.argv[1]=="fetch":fetch(Path(sys.argv[2]))
    else:audit(*map(Path,sys.argv[2:4]))
