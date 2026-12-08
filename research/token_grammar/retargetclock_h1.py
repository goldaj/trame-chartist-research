"""Public Bitcoin retarget metadata; the header time is not first receipt."""
from datetime import datetime,timezone
from hashlib import sha256
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
PROTOCOL="15dbde064e7d2b9aef5afa9b6f3824e86c4dc1de"
HEIGHTS=(628992,631008,681408,683424)
def target(n):
    e=n>>24;m=n&0x7fffff
    assert 0<e<=32 and m>0 and not n&0x800000
    return m<<(8*(e-3)) if e>=3 else m>>(8*(3-e))
def iso(n):return datetime.fromtimestamp(n,tz=timezone.utc).isoformat()
def fetch(h):
    url=f"https://blockstream.info/api/blocks/{h+6}"
    with urlopen(url,timeout=12) as res:
        assert res.status==200
        raw=res.read(50000)
    array=json.loads(raw)
    assert h%2016==0 and [x["height"] for x in array]==list(range(h+6,h-4,-1))
    assert all(x["previousblockhash"]==y["id"] for x,y in zip(array,array[1:]))
    b={x["height"]:x for x in array};old=b[h-1];now=b[h];confirm=b[h+6]
    assert all(b[k]["bits"]==old["bits"] for k in range(h-3,h))
    assert all(b[k]["bits"]==now["bits"] for k in range(h,h+7))
    return dict(boundary=h,sha256=sha256(raw).hexdigest(),
      difficulty_change_pct=100*(target(old["bits"])/target(now["bits"])-1),
      boundary_time=iso(now["timestamp"]),boundary_mtp=iso(now["mediantime"]),
      plus_six_header=iso(confirm["timestamp"]),
      seconds_header_minus_mtp=now["timestamp"]-now["mediantime"],
      seconds_plus_six_minus_header=confirm["timestamp"]-now["timestamp"])
def run(out):
    assert target(0x1d00ffff)==0xffff << (8*(0x1d-3))
    assert target(0x02123400)==0x1234
    with ThreadPoolExecutor(max_workers=2) as p:result=list(p.map(fetch,HEIGHTS))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),boundaries=result),indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
