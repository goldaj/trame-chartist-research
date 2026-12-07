"""Bounded coverage audit of one public pre-2022 ZMQ log."""
import argparse,csv,io,json,re
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha1,sha256
from pathlib import Path
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="0b2b8071c096b49e2b5deb1c402070451d78fe77"
BLOB="ec064a8a543acdace0d93c162f8f2a73ee68ec0c"
URL="https://raw.githubusercontent.com/bitcoin-data/block-arrival-times/main/data/0xb10c_memo-old.csv"
CAP=7*1024**2
END=1_640_995_200_000
DELAY=3*3600_000

def parse(b):
    a={}; counts=Counter()
    for i,(h,block,ms) in enumerate(csv.reader(io.StringIO(b.decode('utf8')))):
        if i==0 and not h.isdecimal():
            assert h.lower().strip() in ("height","block_height","blockheight")
            continue
        ms=int(ms)
        if ms>=END:continue
        h=int(h)
        assert h>=0 and ms>1_230_000_000_000 and re.fullmatch(r"[a-f0-9]{64}",block)
        a[h]=ms;counts[h]+=1
    return {h:v for h,v in a.items() if counts[h]==1},sum(k>1 for k in counts.values())

def result(a):
    z=sorted(a)
    assert z
    best=cur=1; end=z[0]; gaps=0; back=0; too_long=0
    for h,k in zip(z,z[1:]):
        dt=a[k]-a[h]; hole=k-h-1
        gaps+=hole;back+=dt<0;too_long+=dt>DELAY and not hole
        cur=cur+1 if not hole and 0<=dt<=DELAY else 1
        if cur>best: best,end=cur,k
    iso=lambda ms:datetime.fromtimestamp(ms/1000,timezone.utc).isoformat()
    return dict(unique_heights=len(z),height_holes=gaps,nonmonotone_steps=back,
                contiguous_time_gaps_gt_3h=too_long,first_utc=iso(min(a.values())),last_utc=iso(max(a.values())),
                longest_n=best,longest_start_utc=iso(a[end-best+1]),longest_end_utc=iso(a[end]))

def check():
    h="a"*64
    x,y=parse(("\n".join(f"{k},{h},{END-d}" for k,d in ((5,300),(6,200),(8,150),(8,100),(7,0),(9,50)))).encode())
    assert y==1 and set(x)=={5,6,9}
    assert result(x)["longest_n"]==2 and result(x)["height_holes"]==2
    assert result({1:END-2*DELAY,2:END-1})["longest_n"]==1
    return 3

def run(cache,fetch):
    tests=check()
    cache.mkdir(exist_ok=True,parents=True)
    m=cache/"response.json";p=cache/"tape.csv"
    if fetch and not m.exists():m.write_text(json.dumps(acquire(URL,p,CAP)))
    o=json.loads(m.read_text())
    out=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=tests,**o)
    if o.get("status")==200 and p.exists():
        b=p.read_bytes();blob=sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
        out.update(bytes=len(b),verified_git_blob=blob==BLOB,sha256=sha256(b).hexdigest())
        if blob==BLOB:
            try:
                a,n=parse(b);out.update(ambiguous_heights=n,**result(a))
            except (ValueError,AssertionError,TypeError) as e:out.update(qualification_error=type(e).__name__)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.cache,a.fetch),indent=2,sort_keys=True))
