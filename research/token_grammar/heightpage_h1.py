"""Public historical Bitcoin header clock qualification."""
import argparse,json,re
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="1d2b3c4b83560631e4726ae452da1935c130edf9"
URL="https://blockstream.info/api/blocks/630006"
FIRST,LAST,INTERVAL=629999,630006,210000

def phase(h):
    return h%INTERVAL

from research.token_grammar.heightlock_h1 import extract as extract_band

def extract(raw):
    a=json.loads(raw)
    assert isinstance(a,list) and len(a)==10
    a=sorted(a,key=lambda x:x["height"])
    assert [v["height"] for v in a]==list(range(LAST-9,LAST+1))
    v=[u for u in a if FIRST<=u["height"]<=LAST]
    band=extract_band(json.dumps(v).encode())
    before,after=v[0]["bits"],v[1]["bits"]
    assert isinstance(before,int) and isinstance(after,int)
    band.update(page_blocks=len(a),same_difficulty_bits_at_halving=before==after)
    return band

def run(root,out,replay):
    assert phase(FIRST)==209999 and phase(FIRST+1)==0
    root.mkdir(exist_ok=True,parents=True)
    mp=root/"headers.meta"
    bp=root/"headers.body"
    if not replay and not mp.exists(): mp.write_text(json.dumps(acquire(URL,bp,65536)))
    m=json.loads(mp.read_text())
    if bp.exists():
        r=bp.read_bytes()
        m.update(bytes=len(r),body_sha256=sha256(r).hexdigest())
        if m["status"]==200:
            try: m["result"]=extract(r)
            except (TypeError,KeyError,ValueError,AssertionError) as e: m["qualification_error"]=type(e).__name__
    data=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              source=URL,trained=False,**m)
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    print(out.read_text())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    x=p.parse_args()
    run(x.private,x.out,x.replay)
