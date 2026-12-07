"""Public historical Bitcoin header clock qualification."""
import argparse,json,re
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="6fcaf712582b479dbaf595f76768838b2354acdd"
URL="https://mempool.space/api/v1/blocks-bulk/629999/630006"
FIRST,LAST,INTERVAL=629999,630006,210000

def phase(h):
    return h%INTERVAL

def extract(raw):
    a=json.loads(raw)
    assert isinstance(a,list) and len(a)==LAST-FIRST+1
    a=sorted(a,key=lambda x:x["height"])
    assert [v["height"] for v in a]==list(range(FIRST,LAST+1))
    for j,v in enumerate(a):
        assert re.fullmatch(r"[a-f0-9]{64}",v["id"]) and isinstance(v["timestamp"],int)
        assert 1577836800<=v["timestamp"]<1609459200
        if j: assert v["previousblockhash"]==a[j-1]["id"]
    dates=[r["timestamp"] for r in a]
    iso=lambda p:datetime.fromtimestamp(p,timezone.utc).isoformat()
    support=dates[1:7]
    six=max(support)
    return dict(blocks=len(a),continuous_chain=True,halving=iso(dates[1]),sixth_header=iso(dates[6]),
                cutoff_experimental=iso(six+3600),phase_before=phase(FIRST),phase_after=phase(FIRST+1),
                backward_header_time_steps=sum(y<x for x,y in zip(dates,dates[1:])))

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
