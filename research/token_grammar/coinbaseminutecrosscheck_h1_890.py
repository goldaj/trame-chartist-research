"""H1-890: two missing pieces of the bounded Coinbase M1 validation."""
from datetime import timedelta
from hashlib import sha256
import json,sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.error import URLError
from urllib.request import Request,urlopen
from research.token_grammar.coinbaseminutepin_h1_889 import ARCH,EXCHANGE,REV,at,MAX,rest,parquet,aggregate,compare
PROTOCOL="cb53dff0147848633001bea93f2f2e2069403894"
DAY_19="2019-04-10";DAY_21="2021-02-10"
OLD_19="078d1a7738df87e26e69535c718fec12eff7c3f53ddf7bf9db837252362493ad"
OLD_21="a42ae98ff1043e96750cbfce9f735ea6a304608fd879aeaed217adbe8274ebe7"

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    stats={}
    s=at(DAY_19)+timedelta(hours=14)
    p=urlencode(dict(start=s.isoformat(),end=(s+timedelta(hours=4)).isoformat(),granularity=60))
    for filename,url in ((DAY_19+".native.json",EXCHANGE+"?"+p),
                         (DAY_21+".parquet",ARCH+DAY_21+".parquet?download=true")):
        f=root/filename
        if f.exists():raise FileExistsError(f)
        try:
            with urlopen(Request(url,headers={"User-Agent":"TRAME-research source qualification"}),timeout=10) as h:
                b=h.read(MAX+1)
                if len(b)>MAX:raise ValueError("cap")
                f.write_bytes(b);stats[filename]=dict(bytes=len(b),sha256=sha256(b).hexdigest())
        except (URLError,TimeoutError,ValueError) as e:
            stats[filename]=dict(error=type(e).__name__,http=getattr(e,"code",None))
    (root/"attempts.json").write_text(json.dumps(stats,sort_keys=True,indent=2)+"\n")

def audit(old,root,out):
    attempts=json.loads((root/"attempts.json").read_text())
    project=Path(".");details={}
    for d,mir,nat,n in ((DAY_19,old/(DAY_19+".parquet"),root/(DAY_19+".native.json"),14),
                        (DAY_21,root/(DAY_21+".parquet"),old/(DAY_21+".native.json"),10)):
        lo=int(at(d).timestamp());hi=lo+86400;s=lo+n*3600;f=s+4*3600
        e={};details[d]=e
        fixed,fixedsha=(mir,OLD_19) if d==DAY_19 else (nat,OLD_21)
        assert sha256(fixed.read_bytes()).hexdigest()==fixedsha
        if not mir.exists() or not nat.exists():
            e["blocked"]="missing-mirror" if not mir.exists() else "missing-native"
            continue
        new=nat if d==DAY_19 else mir
        assert sha256(new.read_bytes()).hexdigest()==attempts[new.name]["sha256"]
        mb=mir.read_bytes()
        assert len(mb)<=MAX and mb[:4]==mb[-4:]==b"PAR1"
        a,md,types=parquet(mir,lo,hi)
        assert not md["outside"] and not md["idempotent_duplicates"] and len(a)<=1440
        b,nd=rest(nat,s,f,60,300)
        c=compare({k:v for k,v in a.items() if s<=k<f},b)
        count=c["n_overlap"]
        e.update(minute_native=c,mirror_day_rows=len(a),parquet_metadata=md,schema=types,native_metadata=nd,
                 mirror_sha256=sha256(mb).hexdigest(),native_sha256=sha256(nat.read_bytes()).hexdigest(),
                 native_pass=count>=120 and all(x==count for x in c["field_agreements"])
                     and c["first_only"]==c["other_only"]==0)
        for period,buf in ((3600,project/"crossvenue03"/("coinbase_"+d[:7]+".json")),
                           (300,project/"coinbasetail883"/"source"/(d[:7]+".json"))):
            if buf.exists():
                b,_=rest(buf,lo,hi,period,300)
                agg=aggregate(a,lo,hi,period)
                e[f"aggregate_{period}"]=compare(agg,b,1e-7,1e-9)
                e[f"anchor_{period}_sha256"]=sha256(buf.read_bytes()).hexdigest()
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                revision=REV,details=details,attempts=attempts,duckdb="1.4.3",
                additional_native_passes=sum(x.get("native_pass",False) for x in details.values()),trained=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    if sys.argv[1]=="fetch":fetch(Path(sys.argv[2]))
    else:audit(*map(Path,sys.argv[2:5]))
