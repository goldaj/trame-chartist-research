"""Bounded read-only historical USDC event source qualification."""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

FIRST,LAST=9000000,9001023
ADDRESS="0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
TRANSFER="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
ZERO="0x"+"0"*64
CAP=256*1024
PROTOCOL="2dc3c13ede67de06a4034f5e719d838ccd081eeb"

def classify(body, side):
    data=json.loads(body)
    rows=data.get("result")
    if not isinstance(rows,list) or len(rows)>=1000:
        raise ValueError("unexpected envelope or row limit")
    if not rows:
        if data.get("status") not in {"0","1"}:
            raise ValueError("empty status")
        return {"rows":0}
    if data.get("status")!="1":
        raise ValueError("non-success status")
    seen=set()
    timestamps=[]
    for r in rows:
        b=int(r["blockNumber"],16)
        t=int(r["timeStamp"],16)
        key=(b,r["transactionHash"],int(r["logIndex"],16))
        if not (FIRST<=b<=LAST and 1450000000<t<1640995200 and
                r["address"].lower()==ADDRESS and r["topics"][0]==TRANSFER
                and r["topics"][side]==ZERO and key not in seen):
            raise ValueError("non-matching or duplicated log")
        seen.add(key)
        timestamps.append(t)
    return dict(rows=len(rows),timestamp_min=min(timestamps),timestamp_max=max(timestamps))

def acquire(name,side,root):
    url="https://eth.blockscout.com/api?"+urlencode({
        "module":"logs","action":"getLogs","fromBlock":FIRST,"toBlock":LAST,
        "address":ADDRESS,"topic0":TRANSFER,f"topic{side}":ZERO,
        f"topic0_{side}_opr":"and"})
    try:
        try:
            response=urlopen(url,timeout=12)
        except HTTPError as e:
            response=e
        with response:
            status=response.code
            body=response.read(CAP+1)
        if len(body)>CAP:
            return dict(bytes_over_cap=True,status=status)
        (root/(name+".body")).write_bytes(body)
        return dict(status=status)
    except (URLError,TimeoutError,OSError) as exc:
        return dict(error=type(exc).__name__)

def run(root,out,replay):
    root.mkdir(exist_ok=True,parents=True)
    results={}
    for name,side in (("from_zero",1),("to_zero",2)):
        meta=root/(name+".meta")
        if not replay:
            if meta.exists():
                raise RuntimeError("capture already exists; use --replay")
            meta.write_text(json.dumps(acquire(name,side,root)))
        entry=json.loads(meta.read_text())
        results[name]=entry
        bodypath=root/(name+".body")
        if bodypath.exists():
            body=bodypath.read_bytes()
            entry.update(bytes=len(body),response_sha256=sha256(body).hexdigest())
        if entry.get("status")!=200 or not bodypath.exists(): break
        try:
            entry.update(classify(body,side))
        except (ValueError,TypeError,KeyError,IndexError) as exc:
            entry["validation_error"]=type(exc).__name__
            break
    out.parent.mkdir(exist_ok=True,parents=True)
    data=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              first=FIRST,last=LAST,probes=results,trained=False)
    out.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    print(out.read_text())

if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    x=p.parse_args()
    run(x.private,x.out,x.replay)
