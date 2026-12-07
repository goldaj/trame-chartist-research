"""D1-248: one bounded Bitfinex historical public trade slice, summaries only."""
import argparse,json
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from urllib.parse import urlencode
import math
from research.s3r_exotic.shelf_h1_274 import NoRedirect
PROTOCOL="67348e174078eb0eac4641898a1171c2a4827156"
START=int(datetime(2019,10,10,18,tzinfo=timezone.utc).timestamp()*1000)
LIMIT=1000
CAP=256*1024
URL="https://api-pub.bitfinex.com/v2/trades/tBTCUSD/hist?"+urlencode(dict(start=START,end=START+59999,limit=LIMIT,sort=1))

def analyze(rows,start):
    if not isinstance(rows,list) or len(rows)>LIMIT: raise ValueError("invalid_top_level")
    counts=Counter()
    seen=set()
    prev=None
    for row in rows:
        if not (isinstance(row,list) and len(row)==4): raise ValueError("row_schema")
        i,t,a,p=row
        if not (type(i) is int and i>=0 and type(t) is int and start<=t<start+60000 and
                type(a) in (int,float) and math.isfinite(a) and a!=0 and
                type(p) in (int,float) and math.isfinite(p) and p>0):
            raise ValueError("row_domain")
        counts["trades"]+=1
        counts["buy_sign" if a>0 else "sell_sign"]+=1
        counts["id_duplicates"]+=int(i in seen)
        if prev is not None:
            counts["time_ties"]+=int(t==prev)
            counts["time_inversions"]+=int(t<prev)
        seen.add(i);prev=t
    return dict(counts=dict(counts),truncated_possible=len(rows)==LIMIT,
      domain_qualified=bool(rows) and len(rows)<LIMIT and counts["id_duplicates"]==counts["time_inversions"]==0)

def check():
    a=analyze([[17,0,-1.,10.],[18,10,2.,10.],[19,10,2.,11.]],0)
    assert a["domain_qualified"] and a["counts"]["buy_sign"]==2 and a["counts"]["time_ties"]==1
    assert not analyze([[17,2,1.,10.],[17,0,-1.,10.]],0)["domain_qualified"]
    try: analyze([[17,60000,1.,10.]],0)
    except ValueError: pass
    else: raise AssertionError("out-of-slice trade")

def fetch(p,flag):
    st=p.with_suffix(".status.json")
    if p.exists(): return p.read_bytes()
    if st.exists(): return json.loads(st.read_text())
    if not flag: raise FileNotFoundError(p)
    try:
        req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"identity"})
        with build_opener(NoRedirect()).open(req,timeout=12) as res:
            assert res.status==200 and res.geturl()==URL
            blob=res.read(CAP+1)
        if len(blob)>CAP: raise ValueError("payload_cap")
        p.write_bytes(blob)
        return blob
    except HTTPError as e: err={"status":f"http_{e.code}"}
    except (TimeoutError,URLError): err={"status":"network_error"}
    except ValueError as e: err={"status":str(e)}
    st.write_text(json.dumps(err,sort_keys=True)+"\n")
    return err

def run(out,flag):
    check()
    cache=Path("twoside_sources")
    cache.mkdir(exist_ok=True)
    b=fetch(cache/"bitfinex-2019-10-10T18-00Z.json",flag)
    if isinstance(b,bytes):
        assert len(b)<=CAP
        try:
            r=analyze(json.loads(b),START)
            r.update(status="received",size_bytes=len(b),source_sha256=sha256(b).hexdigest())
        except (ValueError,TypeError):
            r=dict(status="unqualified_format",source_sha256=sha256(b).hexdigest())
    else: r=b
    r.update(protocol=PROTOCOL,source=URL,trained=False,
             implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
