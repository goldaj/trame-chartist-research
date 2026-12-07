"""H1-300: bounded Binance spot aggregate trades qualification."""
import argparse
from collections import Counter
import csv
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from zipfile import ZipFile,BadZipFile
from research.s3r_exotic.shelf_h1_274 import NoRedirect
from research.s3r_exotic.printclock_h1_299 import ZIP,URL as MANIFEST
PROTOCOL="80e827a88beffcd53de869f825966f04b8aa5442"
PIN="ae158a6eff5368388da371cd12e9379ed56c837f7c0ce0375d01b76dbbcbfae5"
URL=MANIFEST.removesuffix(".CHECKSUM")
START=int(datetime(2019,1,1,tzinfo=timezone.utc).timestamp()*1000)
MAX=8*2**20
RAW=64*2**20
MIN=60000

def analyze(rows,start):
    info=Counter()
    last_id=last_time=last_source=None
    minutes=set()
    for row in rows:
        if len(row)!=8: raise ValueError("csv_field_count")
        a,p,q,lo,hi,t,m,b=row
        a,lo,hi,t=map(int,(a,lo,hi,t))
        p,q=map(Decimal,(p,q))
        if not (a>=0 and 0<=lo<=hi and start<=t<start+1440*MIN and p.is_finite()
                and q.is_finite() and p>0 and q>0 and m.lower() in ("true","false") and b.lower() in ("true","false")):
            raise ValueError("schema_domain")
        if last_id is not None:
            info["id_inversions_or_ties"]+=int(a<=last_id)
            info["missing_aggregate_ids"]+=max(0,a-last_id-1)
            info["time_inversions"]+=int(t<last_time)
            info["time_ties"]+=int(t==last_time)
            info["source_id_overlaps"]+=int(lo<=last_source)
            info["source_id_gaps"]+=max(0,lo-last_source-1)
        last_id,last_time,last_source=a,t,hi
        minutes.add((t-start)//MIN)
        info["rows"]+=1
        info["buyer_is_maker"]+=int(m.lower()=="true")
    return dict(counts=dict(info),minutes_present=len(minutes),hours_present=len({m//60 for m in minutes}))

def fixtures():
    def row(a,l,t): return [str(a),"4","0.1",str(l),str(l+1),str(t),"True","True"]
    a=analyze([row(1,10,0),row(2,12,0),row(4,17,MIN)],0)
    assert a["counts"]["time_ties"]==1 and a["counts"]["missing_aggregate_ids"]==1
    assert a["counts"]["source_id_gaps"]==3 and a["minutes_present"]==2
    b=analyze([row(2,12,MIN),row(1,10,0)],0)
    for k in ("id_inversions_or_ties","time_inversions","source_id_overlaps"):
        assert b["counts"][k]==1
    try: analyze([row(1,10,-1)],0)
    except ValueError: pass
    else: raise AssertionError("out-of-day record accepted")

def acquire(path,fetch):
    bad=path.with_suffix(".status.json")
    if path.exists(): return path.read_bytes()
    if bad.exists(): return json.loads(bad.read_text())
    if not fetch: raise FileNotFoundError(path)
    try:
        req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"identity"})
        with build_opener(NoRedirect()).open(req,timeout=15) as res:
            assert res.status==200 and res.geturl()==URL
            length=res.headers.get("Content-Length")
            if length and int(length)>MAX: raise ValueError("declared_transfer_ceiling")
            blob=res.read(MAX+1)
        if len(blob)>MAX: raise ValueError("transfer_ceiling")
        if sha256(blob).hexdigest()!=PIN: raise ValueError("manifest_mismatch")
        path.write_bytes(blob)
        return blob
    except HTTPError as e: err={"status":f"http_{e.code}"}
    except (TimeoutError,URLError): err={"status":"network_error"}
    except ValueError as e: err={"status":str(e)}
    bad.write_text(json.dumps(err,sort_keys=True)+"\n")
    return err

def run(out,fetch):
    fixtures()
    blob=acquire(Path("printclock_sources")/ZIP,fetch)
    if isinstance(blob,bytes):
        assert len(blob)<=MAX and sha256(blob).hexdigest()==PIN
        try:
            with ZipFile(BytesIO(blob)) as z:
                m=z.infolist()
                if len(m)!=1 or m[0].filename!=ZIP[:-4]+".csv" or m[0].file_size>RAW:
                    raise ValueError("zip_member_domain")
                with z.open(m[0]) as member:
                    raw=member.read(RAW+1)
                if len(raw)>RAW: raise ValueError("decoded_ceiling")
            r=analyze(csv.reader(raw.decode("ascii").splitlines()),START)
            r.update(status="qualified_format",gzip_or_zip_bytes=len(blob),decoded_bytes=len(raw),source_sha256=PIN)
        except (ValueError,ArithmeticError,BadZipFile):
            r={"status":"unqualified_format","source_sha256":PIN}
    else: r=blob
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
