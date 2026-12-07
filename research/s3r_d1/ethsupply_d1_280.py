"""One fixed read-only historical state probe; not a market prediction."""
import argparse,json,re
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from research.s3r_exotic.shelf_h1_274 import NoRedirect
PROTOCOL="eb6d55f884b6f01e1c7c0fb75e5b88ce5b194631"
URL="https://ethereum-rpc.publicnode.com"
N=9000000
ADDRESS="0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
CAP=64*1024

def ask(root,method,params,fetch):
    path=root/(method+".json")
    note=path.with_suffix(".status.json")
    if note.exists():return None,json.loads(note.read_text())
    if not path.exists():
        if not fetch: raise FileNotFoundError(path)
        try:
            body=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
            req=Request(URL,data=body,headers={"Content-Type":"application/json","User-Agent":"TRAME-historical-research/1",
                                              "Accept-Encoding":"identity"})
            with build_opener(NoRedirect()).open(req,timeout=12) as res:
                assert res.status==200 and res.geturl().rstrip("/")==URL
                raw=res.read(CAP+1)
            if len(raw)>CAP: raise ValueError("payload_cap")
            path.write_bytes(raw)
        except HTTPError as e: err={"status":f"http_{e.code}"}
        except (URLError,TimeoutError): err={"status":"network_error"}
        except ValueError as e: err={"status":str(e)}
        else: err=None
        if err is not None:
            note.write_text(json.dumps(err,sort_keys=True)+"\n")
            return None,err
    raw=path.read_bytes()
    d=json.loads(raw)
    assert d["id"]==1 and d["jsonrpc"]=="2.0"
    rec=dict(bytes=len(raw),sha256=sha256(raw).hexdigest())
    if "error" in d:
        return None,dict(rec,status="rpc_error",error_code=d["error"]["code"])
    return d["result"],dict(rec,status="received")

def run(out,fetch):
    root=Path("stable_supply_sources")/"block9000000"
    root.mkdir(exist_ok=True,parents=True)
    chain,c=ask(root,"eth_chainId",[],fetch)
    rec={"chain":c}
    if chain=="0x1":
        h,d=ask(root,"eth_getBlockByNumber",[hex(N),False],fetch)
        rec["block"]=d
        if h is not None:
            e=int(h["timestamp"],16)
            assert int(h["number"],16)==N and 1546300800<=e<1640995200
            d.update(timestamp_utc=datetime.fromtimestamp(e,tz=timezone.utc).isoformat(),hash=h["hash"],height=N)
            v,s=ask(root,"eth_call",[dict(to=ADDRESS,data="0x18160ddd"),hex(N)],fetch)
            rec["historical_supply"]=s
            if v is not None:
                s.update(valid_uint256=bool(re.fullmatch(r"0x[0-9a-f]{64}",v) and int(v,16)>0))
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           source=URL,contract=ADDRESS,checks=rec,trained=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
