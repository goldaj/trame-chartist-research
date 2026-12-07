"""A bounded replication of timestamp and order-book parsing over two new minutes."""
import argparse
from gzip import GzipFile
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from urllib.error import HTTPError,URLError
from urllib.request import build_opener,Request
from research.s3r_exotic.booktick_h1_285 import LIMIT,RAW,URL,ns,NoRedirect,check as clock_check
from research.s3r_exotic.bookstate_h1_286 import PIN,replay,slices,check

PROTOCOL="e1e00f802c6322a9af8186f0da6380868c2a8a75"
DAYS=("2019-07-01","2020-07-01","2021-07-01")


def read(p,date,fetch):
    bad=p.with_suffix(".status.json")
    if p.exists(): return p.read_bytes()
    if bad.exists(): return json.loads(bad.read_text())
    if not fetch or date==DAYS[0]: raise FileNotFoundError(p)
    url=URL.replace(DAYS[0],date)
    req=Request(url,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"gzip"})
    try:
        with build_opener(NoRedirect()).open(req,timeout=12) as res:
            assert res.status==200 and res.geturl()==url
            v=res.read(LIMIT+1)
            if res.headers.get("Content-Encoding","").lower()!="gzip":
                raise ValueError("unexpected_encoding")
        if len(v)>LIMIT: raise ValueError("compressed_byte_ceiling")
        p.write_bytes(v)
        return v
    except HTTPError as e:
        error=dict(status=f"http_{e.code}")
    except (TimeoutError,URLError):
        error=dict(status="network_error")
    except ValueError as e:
        error=dict(status=str(e))
    bad.write_text(json.dumps(error)+"\n")
    return error


def records(blob,minute):
    if len(blob)>LIMIT: raise ValueError("compressed_byte_ceiling")
    with GzipFile(fileobj=BytesIO(blob)) as stream:
        raw=stream.read(RAW+1)
    if len(raw)>RAW: raise ValueError("decoded_byte_ceiling")
    rows=[]
    for line in raw.decode().splitlines():
        if line.strip().lower()=="disconnect":
            rows.append((None,{"event":"disconnect"}))
        elif line.strip():
            r,sp,body=line.partition(" ")
            t=ns(r)
            msg=json.loads(body)
            if not (minute<=t<minute+60*10**9 and isinstance(msg,dict)):
                raise ValueError("unexpected_message")
            rows.append((t,msg))
    return rows,len(raw)


def assess(b,date):
    minute=ns(date+"T00:00:00Z")
    rows,nraw=records(b,minute)
    c,top,_=replay(rows)
    cuts=[]
    for sec in (10,30,50):
        a,both=slices(rows,minute+sec*10**9)
        _,left,la=replay(a);_,right,lb=replay(both)
        joint=left is not None and right is not None
        cuts.append(dict(sec=sec,qualified=joint,receive_count=len(a),native_count=len(both),
           native_only=sum(x not in a for x in both),any_level_differs=la!=lb if joint else None,
           best_prices_differ=left[:2]!=right[:2] if joint else None,
           best_sizes_differ=left[2:]!=right[2:] if joint else None))
    return dict(status="received",messages=len(rows),gzip_sha256=sha256(b).hexdigest(),
                gzip_bytes=len(b),decoded_bytes=nraw,counts=dict(c),end_valid=top is not None,cuts=cuts)


def run(cache,out,fetch):
    clock_check()
    check()
    cache.mkdir(parents=True,exist_ok=True)
    total={}
    denied=False
    for date in DAYS:
        v=read(cache/f"bitstamp-{date}-m0.gz",date,fetch) if not denied else dict(status="not_requested_after_denial")
        if isinstance(v,bytes):
            if date==DAYS[0]: assert sha256(v).hexdigest()==PIN
            try:
                a=assess(v,date)
            except (ValueError,OSError) as e:
                a=dict(status="format_or_size_unqualified",kind=type(e).__name__)
        else:
            a=v
            denied=a["status"] in ("http_403","http_429")
        total[date]=a
    summary=dict(protocol=PROTOCOL,days=total,trained=False,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    print(json.dumps(summary,sort_keys=True))


if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("--out",type=Path,required=True)
    arg.add_argument("--cache",type=Path,default=Path("booktick_sources"))
    arg.add_argument("--fetch",action="store_true")
    a=arg.parse_args()
    run(a.cache,a.out,a.fetch)
