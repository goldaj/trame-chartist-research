"""H1-299: retrieve one small official CHECKSUM, not the underlying archive."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from research.s3r_exotic.shelf_h1_274 import NoRedirect
PROTOCOL="f43ec4d898b98ca86e9b6aa92af839e787958a0d"
ZIP="BTCUSDT-aggTrades-2019-01-01.zip"
URL="https://data.binance.vision/data/spot/daily/aggTrades/BTCUSDT/"+ZIP+".CHECKSUM"

def parse(blob):
    if len(blob)>2048: raise ValueError("ceiling")
    line=blob.decode("ascii").strip()
    match=re.fullmatch(r"([0-9a-f]{64})[ \t]+\*?"+re.escape(ZIP),line)
    if not match: raise ValueError("invalid_checksum_record")
    return match[1]

def get(path, fetch):
    if path.exists(): return json.loads(path.read_text())
    if not fetch: raise FileNotFoundError(path)
    try:
        req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"identity"})
        with build_opener(NoRedirect()).open(req,timeout=10) as res:
            assert res.status==200 and res.geturl()==URL
            blob=res.read(2049)
        result={"status":"manifest_only","expected_zip_sha256":parse(blob),
                "manifest_sha256":sha256(blob).hexdigest(),"manifest_bytes":len(blob)}
    except HTTPError as e: result={"status":f"http_{e.code}"}
    except (TimeoutError,URLError): result={"status":"network_error"}
    except ValueError as e: result={"status":str(e)}
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(result,sort_keys=True)+"\n")
    return result

def run(out,fetch):
    assert parse(("a"*64+"  "+ZIP+"\n").encode())=="a"*64
    for bad in (b"example",b"a"*2050,("a"*64+"  other.zip").encode()):
        try: parse(bad)
        except ValueError: pass
        else: raise AssertionError("incorrect manifest accepted")
    m=get(Path("printclock_sources/checksum-result.json"),fetch)
    m.update(protocol=PROTOCOL,source=URL,zip_downloaded=False,trained=False,
             implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(m,indent=2,sort_keys=True)+"\n")
    print(json.dumps(m,sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
