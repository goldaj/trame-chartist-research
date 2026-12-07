"""Descriptive gate for contiguous block-count segments."""
import argparse,csv,io,json,re
from hashlib import sha256
from pathlib import Path
from statistics import median
from research.token_grammar.arrivalfix_h1 import BLOBS,HOUR

PROTOCOL="b95963ad5cbfd7e0e47f8014863d766db153dedf"

def parse(z):
    out={}
    for h,block,ms in csv.reader(io.StringIO(z)):
        h,ms=int(h),int(ms)
        assert h not in out and re.fullmatch(r"[a-f0-9]{64}",block)
        assert 1589068800000<=ms<1589328000000
        out[h]=(block,ms)
    assert len(out)==120
    return out

def groups(observed,low,high,origin=None):
    out=[]
    for h in range(low,high-5,6):
        keys=list(range(h,h+7))
        if not all(i in observed for i in keys):continue
        times=[observed[k] for k in keys]
        if times!=sorted(times):continue
        gate=max(times)+HOUR
        if origin is not None and gate>origin:continue
        out.append((h,h+6,times[-1]-times[0],gate))
    return out

def check():
    f={i:i*100 for i in range(13)}
    origin=HOUR+600
    a=groups(f,0,12,origin)
    assert len(a)==1 and a[0][2]==600
    f[12]+=50000
    assert a==groups(f,0,12,origin)
    del f[2]
    assert not groups(f,0,12,origin)
    return 3

def run(path):
    checks=check()
    src=json.loads(path.read_text())
    assert {k:v["sha"] for k,v in src.items()}=={k:BLOBS[k] for k in ("KIT_monitor1","KIT_monitor2")}
    pins={k:sha256(v["content"].encode()).hexdigest() for k,v in src.items()}
    a,b=[parse(src[k]["content"]) for k in ("KIT_monitor1","KIT_monitor2")]
    common=sorted(a.keys()&b.keys())
    assert all(a[k][0]==b[k][0] for k in common)
    lo,hi=common[0],common[-1]
    obs={k:max(a[k][1],b[k][1]) for k in common}
    measures=groups(obs,lo,hi)
    dur=[r[2] for r in measures]
    return dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=checks,
                slice_sha256=pins,heights_common=len(common),missing_in_common_span=hi-lo+1-len(common),
                six_block_segments=len(dur),segment_duration_minutes=[round(f(dur)/60000,3) for f in (min,median,max)],
                segments_shorter_than_hour=sum(t<HOUR for t in dur),
                segments_longer_than_hour=sum(t>HOUR for t in dur),
                max_observer_gap_ms=max(abs(a[k][1]-b[k][1]) for k in common))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--slices",type=Path,required=True)
    print(json.dumps(run(p.parse_args().slices),indent=2,sort_keys=True))
