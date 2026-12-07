"""Small independent anchor for the block-height clock, not a price model."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
from statistics import median
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="dba96121fa16052a7c04db5824b9105ec2b63845"
ENDPOINTS=(439996,440006)
START=439987
ANCHOR=440000

def extract(a):
    rows=sorted(a,key=lambda r:r["height"])
    assert [r["height"] for r in rows]==list(range(START,ANCHOR+7))
    ts=[]
    for i,r in enumerate(rows):
        if i: assert r["previousblockhash"]==rows[i-1]["id"]
        assert re.fullmatch(r"[a-f0-9]{64}",r["id"])
        assert isinstance(r["timestamp"],int)
        assert datetime.fromtimestamp(r["timestamp"],timezone.utc).year==2016
        ts.append(r["timestamp"])
    k=ANCHOR-START
    for i in range(k,k+7):
        assert rows[i]["mediantime"]==median(ts[i-10:i+1])
    iso=lambda a:datetime.fromtimestamp(a,timezone.utc).isoformat()
    end=max(ts[k:k+7])
    phase=ANCHOR%210000
    assert phase==20000
    return dict(blocks_checked=len(rows),median_times_checked=7,anchor_height=ANCHOR,phase=phase,
                declared_anchor_time=iso(ts[k]),gate_not_reception=iso(end+3600),
                backward_header_time_steps=sum(b<a for a,b in zip(ts,ts[1:])))

def check():
    a=[]
    for i,k in enumerate(range(START,ANCHOR+7)):
        t=1479000000+i*600
        a.append(dict(height=k,id=f"{i:064x}",previousblockhash=f"{max(i-1,0):064x}",
                      timestamp=t,mediantime=t-3000))
    assert extract(a)["phase"]==20000
    for k in ("mediantime","previousblockhash"):
        x=a[-1][k];a[-1][k]="bad"
        try: extract(a)
        except AssertionError: pass
        else: raise AssertionError("corruption accepted")
        finally: a[-1][k]=x
    return 3

def run(root,replay):
    tests=check(); info={}; pieces=[]
    root.mkdir(exist_ok=True,parents=True)
    for k in ENDPOINTS:
        bp=root/f"{k}.body"; mp=root/f"{k}.meta"
        u=f"https://blockstream.info/api/blocks/{k}"
        if not replay and not mp.exists(): mp.write_text(json.dumps(acquire(u,bp,65536)))
        r=info[str(k)]=json.loads(mp.read_text())
        if r.get("status")!=200 or not bp.exists(): continue
        b=bp.read_bytes();r.update(bytes=len(b),body_sha256=sha256(b).hexdigest())
        try:
            q=json.loads(b)
            assert isinstance(q,list) and len(q)==10
            assert sorted(x["height"] for x in q)==list(range(k-9,k+1))
            pieces.extend(q)
        except (ValueError,TypeError,KeyError,AssertionError) as e:
            r["parse_error"]=type(e).__name__
    out=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=tests,requests=info)
    if len(pieces)==20:
        try: out["anchor"]=extract(pieces)
        except (ValueError,TypeError,KeyError,AssertionError) as e: out["validation_error"]=type(e).__name__
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.replay),indent=2,sort_keys=True))
