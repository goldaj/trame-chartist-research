"""One fixed Kraken spot page; provenance and coverage only."""
import argparse,json,math
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from research.s3r_exotic.shelf_h1_274 import NoRedirect
PROTOCOL="1ced25855a7bba7189b6b98165b5625f4c39ce6b"
START=int(datetime(2019,1,17,18,tzinfo=timezone.utc).timestamp())
URL=f"https://api.kraken.com/0/public/Trades?pair=XBTUSD&since={START*10**9}"
CAP=512*1024

def fetch(p,run):
    s=p.with_suffix(".status.json")
    if s.exists(): return json.loads(s.read_text())
    if p.exists(): return p.read_bytes()
    if not run: raise FileNotFoundError(p)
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
    s.write_text(json.dumps(err,sort_keys=True)+"\n")
    return err

def analyze(z):
    if z["error"]: return dict(status="api_error")
    o=z["result"]
    key,=(k for k in o if k!="last")
    a=o[key]
    ts=[];side=[];ids=[]
    assert key in ("XXBTZUSD","XBTUSD") and 0<len(a)<=1000 and int(o["last"])>START*10**9
    for row in a:
        assert len(row) in (6,7)
        p0,v0,t,s,k,m,*i=row
        p,v=float(p0),float(v0)
        assert 0<p<math.inf and 0<v<math.inf and START<=t<START+21600 and s in ("b","s")
        ts.append(t);side.append(s)
        ids.extend(i)
    dt=[b-a for a,b in zip(ts,ts[1:])]
    assert all(x>=0 for x in dt) and (not ids or len(ids)==len(a)==len(set(ids)))
    return dict(status="received",pair=key,rows=len(a),buys=side.count("b"),sells=side.count("s"),
                first_offset_seconds=ts[0]-START,last_offset_seconds=ts[-1]-START,timestamp_ties=dt.count(0),
                oldest_trades_only=len(a)==1000,unique_ids_present=len(ids)==len(a))

def run(out,network):
    h={"error":[],"result":{"XXBTZUSD":[["1","2",START,"b","m","",17]],"last":str(START*10**9+1000)}}
    assert analyze(h)["buys"]==1
    cache=Path("kraken_sources")
    cache.mkdir(exist_ok=True)
    b=fetch(cache/"xbtusd-2019-01-17-page1.json",network)
    if isinstance(b,bytes):
        try: q=analyze(json.loads(b))
        except (AssertionError,KeyError,ValueError,TypeError):
            q=dict(status="unqualified_format_or_domain")
        q.update(bytes=len(b),source_sha256=sha256(b).hexdigest())
    else: q=b
    q.update(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
             source=URL,trained=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(q,sort_keys=True,indent=2)+"\n")
    print(json.dumps(q,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
