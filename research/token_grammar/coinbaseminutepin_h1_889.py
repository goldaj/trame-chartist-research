"""H1-889: bounded Coinbase minute mirror qualification; no forecast fitting."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json,math,sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.error import URLError
from urllib.request import Request,urlopen
PROTOCOL="66933a442545c1f948f1923cc0e3ec42a08e0a52"
DAYS=("2015-07-20","2019-04-10","2021-02-10")
REV="36fcf0e36b2fc8db0ad876079f924e269d33966f"
ARCH="https://huggingface.co/datasets/Strutf/where-is-my-crypto-going/resolve/"+REV+"/parquet/btc-usd-1m/"
EXCHANGE="https://api.exchange.coinbase.com/products/BTC-USD/candles"
SHA0="bb82b18e1fc9a3c2ae1499b3f96a006bbd06471bb6e154d198b6205d4039e8c5"
MAX=128*1024

def at(d):
    return datetime.fromisoformat(d).replace(tzinfo=timezone.utc)

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    stats={}
    for d in DAYS:
        t=at(d)+timedelta(hours=10)
        fmt=lambda z:z.isoformat()
        params=urlencode(dict(start=fmt(t),end=fmt(t+timedelta(hours=4)),granularity=60))
        for filename,uri in ((d+".parquet",ARCH+d+".parquet"),(d+".native.json",EXCHANGE+"?"+params)):
            f=root/filename
            if f.exists():raise FileExistsError(f)
            try:
                with urlopen(Request(uri,headers={"User-Agent":"TRAME-research source qualification"}),timeout=7) as h:
                    b=h.read(MAX+1)
                    if len(b)>MAX:raise ValueError("cap")
                    f.write_bytes(b)
                    stats[filename]=dict(bytes=len(b),sha256=sha256(b).hexdigest())
            except (URLError,TimeoutError,ValueError) as e:
                stats[filename]=dict(error=type(e).__name__,http=getattr(e,"code",None))
    (root/"attempts.json").write_text(json.dumps(stats,sort_keys=True,indent=2)+"\n")

def valid(rows,start,end,step):
    data={};outside=0;duplicates=0
    for t,*k in rows:
        t1=int(t)
        if t!=t1 or t1%step:raise ValueError("bad-clock")
        if not start<=t1<end:
            outside+=1;continue
        o,h,l,c,v=k
        if not (all(math.isfinite(x) for x in k) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0):
            raise ValueError("malformed-OHLCV")
        if t1 in data:
            if k!=data[t1]:raise ValueError("conflicting-duplicate")
            duplicates+=1
        data[t1]=k
    zero=sum(z[-1]==0 for z in data.values())
    return {t:z for t,z in data.items() if z[-1]>0},dict(outside=outside,idempotent_duplicates=duplicates,zero_volume=zero)

def rest(f,low,high,step,cap):
    raw=json.loads(f.read_bytes())
    if not isinstance(raw,list) or len(raw)>cap:raise ValueError("rest-size")
    return valid([(t,o,h,l,c,v) for t,l,h,o,c,v in raw],low,high,step)

def parquet(f,low,high):
    import duckdb
    con=duckdb.connect(":memory:",config={"enable_external_access":"true","autoload_known_extensions":"false","autoinstall_known_extensions":"false","threads":1})
    try:
        # Parameter binding prevents any filename from becoming executable SQL.
        columns=con.execute("SELECT * FROM read_parquet(?) LIMIT 0",[str(f)]).description
        types={a[0]:str(a[1]) for a in columns}
        timekeys=[k for k in ("timestamp","datetime","date","time","datetime_utc","open_time") if k in types]
        if len(timekeys)!=1 or not {"open","high","low","close","volume"}.issubset(types):raise ValueError("parquet-schema:"+repr(types))
        k=timekeys[0]
        if "TIMESTAMP" not in types[k]:raise ValueError("parquet-clock:"+repr(types))
        if types[k] not in ("TIMESTAMP WITH TIME ZONE","TIMESTAMPTZ"):raise ValueError("parquet-clock-not-utc:"+repr(types))
        rows=con.execute(f'SELECT epoch("{k}"), "open","high","low","close","volume" FROM read_parquet(?) LIMIT 2001',[str(f)]).fetchall()
        if len(rows)>2000:raise ValueError("parquet-size")
        z,stats=valid(rows,low,high,60)
        if not z:raise ValueError("no-day-rows")
        return z,stats,types
    finally:
        con.close()

def aggregate(data,start,end,step):
    ans={}
    for k in range(start,end,step):
        seq=[data.get(t) for t in range(k,k+step,60)]
        if any(z is None for z in seq):continue
        ans[k]=[seq[0][0],max(z[1] for z in seq),min(z[2] for z in seq),seq[-1][3],math.fsum(z[4] for z in seq)]
    return ans

def compare(a,b,absvol=1e-8,relvol=0):
    keys=a.keys()&b.keys()
    good=[sum(math.isclose(a[t][k],b[t][k],abs_tol=1e-8 if k<4 else absvol,
             rel_tol=0. if k<4 else relvol) for t in keys) for k in range(5)]
    return dict(n_overlap=len(keys),field_agreements=good,first_only=len(a.keys()-b.keys()),other_only=len(b.keys()-a.keys()))

def audit(root,out):
    attempts=json.loads((root/"attempts.json").read_text())
    project=Path(".")
    notes={}
    for d in DAYS:
        lo=int(at(d).timestamp());hi=lo+86400
        native_lo=lo+10*3600;native_hi=lo+14*3600
        data=root/(d+".parquet")
        f=root/(d+".native.json")
        e={}
        notes[d]=e
        if data.exists():
            raw=data.read_bytes();pinned=sha256(raw).hexdigest()
            e["mirror_bytes"]=len(raw)
            e["mirror_sha256"]=pinned
            assert len(raw)<=MAX and pinned==attempts[data.name]["sha256"]
            if d==DAYS[0] and pinned!=SHA0:
                e["rejected"]="start-file-sha-mismatch";continue
            if not (raw[:4]==raw[-4:]==b"PAR1"):
                e["rejected"]="parquet-magic";continue
        else:continue
        try:
            a,ast,types=parquet(data,lo,hi)
        except (ValueError,ImportError) as ex:
            e["rejected"]=str(ex)
            continue
        e.update(rows=len(a),parquet_metadata=ast,schema=types,minute_gaps=1440-len(a))
        if ast["outside"] or ast["idempotent_duplicates"]:
            e["rejected"]="out-of-day-or-nonunique";continue
        if f.exists():
            b,meta=rest(f,native_lo,native_hi,60,300)
            e["minute_native"]=compare({k:v for k,v in a.items() if native_lo<=k<native_hi},b)
            e["native_metadata"]=meta
        for period,buf in ((3600,project/"crossvenue03"/("coinbase_"+d[:7]+".json")),
                           (300,project/"coinbasetail883"/"source"/(d[:7]+".json"))):
            if buf.exists():
                b,_=rest(buf,lo,hi,period,300)
                agg=aggregate(a,lo,hi,period)
                e[f"aggregate_{period}"]=compare(agg,b,1e-7,1e-9)
                e[f"anchor_{period}_sha256"]=sha256(buf.read_bytes()).hexdigest()
    valid_days=sum(v.get("minute_native",{}).get("n_overlap",0)>=120 and
        all(x==v["minute_native"]["n_overlap"] for x in v["minute_native"]["field_agreements"]) and
        v["minute_native"]["first_only"]==v["minute_native"]["other_only"]==0 for v in notes.values())
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      attempts=attempts,revision=REV,details=notes,native_matched_days=valid_days,trained=False,
      scope="3 chosen historical days; not proof of entire archive, cadence, or feed receipt")
    out.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    if sys.argv[1]=="fetch":fetch(Path(sys.argv[2]))
    else:audit(Path(sys.argv[2]),Path(sys.argv[3]))
