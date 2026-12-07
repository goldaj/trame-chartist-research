"""Audit narrow arrival fixtures against the H1-377 header cache."""
import argparse
import csv
from datetime import datetime,timezone
from hashlib import sha256
import io
import json
from pathlib import Path
import re

PROTOCOL="1170eb1648f70c0f0568408ab04bc862a5e75164"
HOUR=3600_000
ANCHOR=630000
BLOBS={"KIT_monitor1":"587500c4d583959880e656b9d531a017df92d5c2",
       "KIT_monitor2":"715cead64f62213cd2096655a1d50df8a2243a9d",
       "0xb10c_memo-old":"ec064a8a543acdace0d93c162f8f2a73ee68ec0c"}
HEADER_PIN="86d17945514fa4fae4f5272bed86809aa36862243e1b62862664bbe32c2c8fbe"

def parse(text):
    out={}
    for h,block,ms in csv.reader(io.StringIO(text)):
        h,ms=int(h),int(ms)
        if ANCHOR<=h<ANCHOR+8:
            assert h not in out and re.fullmatch(r"[a-f0-9]{64}",block)
            assert 1589155200000<=ms<1589241600000
            out[h]=(block,ms)
    assert set(out)==set(range(ANCHOR,ANCHOR+8))
    return out

def ceil_h(ms):
    return ((ms+HOUR-1)//HOUR)*HOUR

def eligible(times,n):
    assert n in (6,7)
    return ceil_h(max(times[:n])+HOUR)

def iso(ms):
    return datetime.fromtimestamp(ms/1000,timezone.utc).isoformat(timespec="milliseconds")

def run(slices,header):
    a=json.loads(slices.read_text()); m={}
    assert {k:v["sha"] for k,v in a.items()}==BLOBS
    slices_pins={k:sha256(v["content"].encode()).hexdigest() for k,v in a.items()}
    for k,v in a.items(): m[k]=parse(v["content"])
    h=header.read_bytes();assert sha256(h).hexdigest()==HEADER_PIN
    ref={p["height"]:p for p in json.loads(h)}
    assert all(v[i][0]==ref[i]["id"] for v in m.values() for i in range(ANCHOR,ANCHOR+7))
    spans={}
    for i in range(ANCHOR,ANCHOR+8):
        assert len({v[i][0] for v in m.values()})==1
        z=[v[i][1] for v in m.values()]
        spans[i]=(min(z),max(z))
    gates={}
    for name,n in (("6_inclusive",6),("6_successors",7)):
        obs=[spans[i][1] for i in range(ANCHOR,ANCHOR+n)]
        headers=[ref[i]["timestamp"]*1000 for i in range(ANCHOR,ANCHOR+n)]
        gates[name]={"observer_gate":iso(eligible(obs,n)),"header_gate":iso(eligible(headers,n))}
    assert gates["6_inclusive"]["observer_gate"].startswith("2020-05-11T22:00:")
    assert gates["6_successors"]["observer_gate"].startswith("2020-05-11T23:00:")
    # Independently reviewed 440006 arrival upper bound plus 1h,
    # not re-extracted in this cycle.
    pre=datetime.fromisoformat("2016-11-22T02:06:27.492+00:00")
    pre_gate=iso(ceil_h(round(pre.timestamp()*1000)+HOUR))
    assert pre_gate.startswith("2016-11-22T04:00:")
    return dict(protocol=PROTOCOL,source_blobs=BLOBS,slice_sha256=slices_pins,header_sha256=HEADER_PIN,
                matched_hashes_between_logs=8,matched_hashes_to_header_cache=7,
                max_observer_span_ms=max(b-a for a,b in spans.values()),
                halving_observer_time=[iso(v) for v in spans[ANCHOR]],
                gates=gates,preanchor_gate_independent_fixture=pre_gate,btc_fit=False)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--slices",type=Path,required=True)
    p.add_argument("--header",type=Path,required=True)
    a=p.parse_args()
    print(json.dumps(run(a.slices,a.header),indent=2,sort_keys=True))
