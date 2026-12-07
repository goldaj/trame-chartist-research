"""H1-292: bounded contiguous replay and snapshot recovery audit."""
import argparse
from gzip import GzipFile
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from research.s3r_exotic import bookstate_h1_286 as state
from research.s3r_exotic.booktick_h1_285 import LIMIT,RAW,URL,ns
from research.s3r_exotic.bookreplay_h1_288 import read,records
from research.s3r_exotic.bookfault_h1_289 import PIN,UPSTREAM
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from research.s3r_exotic.booktick_h1_285 import NoRedirect
PROTOCOL="936634f52ace0935145b69c9c552e761830e0650"
DATE="2021-07-01"
MIN=60*10**9
START=ns(DATE+"T00:00:00Z")
URL5=URL.replace("2019-07-01",DATE).replace("sliceSize=1","sliceSize=5")

def unpack(blob):
    if len(blob)>LIMIT: raise ValueError("gzip_ceiling")
    with GzipFile(fileobj=BytesIO(blob)) as stream: raw=stream.read(RAW+1)
    if len(raw)>RAW: raise ValueError("raw_ceiling")
    parts=[[] for _ in range(5)]
    idx=0
    for line in raw.decode().splitlines():
        if line.strip().lower()=="disconnect": parts[idx].append((None,{"event":"disconnect"}))
        elif line.strip():
            r,sep,v=line.partition(" ")
            t=ns(r)
            new=(t-START)//MIN
            if not idx<=new<5: raise ValueError("outside_ordered_slice")
            idx=new
            msg=json.loads(v)
            if not isinstance(msg,dict): raise ValueError("schema")
            parts[idx].append((t,msg))
    return parts,len(raw)

def assess(parts):
    full=[]; stale=False; prior_invalid=False; result=[]
    for i,block in enumerate(parts,1):
        fresh_recoveries=0
        for row in block:
            full.append(row)
            c,top,_=state.replay(full)
            ok=top is not None
            if prior_invalid and ok:
                assert row[1].get("event")=="snapshot" and row[1].get("generated") is True
                fresh_recoveries+=1
                prior_invalid=False
            if not ok and stale: prior_invalid=True
            stale|=ok
        counts,top,_=state.replay(full)
        single,one,_=state.replay(block)
        result.append(dict(minute=i,messages=len(block),fresh_recoveries=fresh_recoveries,
             strict_valid=top is not None,stale_witness_valid=stale,isolated_valid=one is not None,
             cumulative_counts=dict(counts),isolated_counts=dict(single)))
    return result

def check():
    state.check()
    def m(e,b,a): return dict(channel=state.CHANNEL,event=e,generated=e=="snapshot",data=dict(bids=b,asks=a))
    snap=m("snapshot",[["9","4"]],[["11","4"]])
    cross=m("data",[["12","4"]],[])
    delta=m("data",[],[["11","7"]])
    a=assess([[(0,snap),(1,cross)],[(MIN,delta)],[(2*MIN,snap)],[(3*MIN,delta)],[]])
    assert [r["strict_valid"] for r in a]==[False,False,True,True,True]
    assert [r["stale_witness_valid"] for r in a]==[True]*5
    assert a[2]["fresh_recoveries"]==1 and not a[3]["isolated_valid"]

def get(p,fetch):
    bad=p.with_suffix(".status.json")
    if p.exists(): return p.read_bytes()
    if bad.exists(): return json.loads(bad.read_text())
    if not fetch: raise FileNotFoundError(p)
    req=Request(URL5,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"gzip"})
    try:
        with build_opener(NoRedirect()).open(req,timeout=12) as res:
            assert res.status==200 and res.geturl()==URL5
            v=res.read(LIMIT+1)
            if res.headers.get("Content-Encoding","").lower()!="gzip": raise ValueError("encoding")
        if len(v)>LIMIT: raise ValueError("gzip_ceiling")
        p.write_bytes(v)
        return v
    except HTTPError as e: err={"status":f"http_{e.code}"}
    except (TimeoutError,URLError): err={"status":"network_error"}
    except ValueError as e: err={"status":str(e)}
    bad.write_text(json.dumps(err)+"\n")
    return err

def run(out,fetch):
    check()
    assert sha256(Path(state.__file__).read_bytes()).hexdigest()==UPSTREAM
    root=Path("booktick_sources")
    frozen=(root/f"bitstamp-{DATE}-m0.gz").read_bytes()
    assert sha256(frozen).hexdigest()==PIN
    frozen_rows,_=records(frozen,START)
    v=get(root/f"bitstamp-{DATE}-five.gz",fetch)
    if isinstance(v,bytes):
        try:
            parts,decoded=unpack(v)
            a=assess(parts)
            w,top,_=state.replay(frozen_rows)
            joint=a[0]["cumulative_counts"]==dict(w) and a[0]["strict_valid"]==(top is not None)
            v=dict(status="received",gzip_sha256=sha256(v).hexdigest(),gzip_bytes=len(v),
                  decoded_bytes=decoded,minute_one_replicates_counts=joint,minutes=a)
        except (ValueError,OSError) as exc: v=dict(status="format_or_size_unqualified",kind=type(exc).__name__)
    v.update(protocol=PROTOCOL,upstream_sha256=UPSTREAM,trained=False,
             implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(v,indent=2,sort_keys=True)+"\n")
    print(json.dumps(v,sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
