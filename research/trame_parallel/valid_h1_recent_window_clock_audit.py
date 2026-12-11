"""Check explicit M1 input clocks in the frozen 11-run H1 pool."""
import re,json,hashlib
from pathlib import Path
C=chr(10)
ROOT=Path("research/token_grammar")
HOUR=3600
def read_clock(lines):
    z=[x.strip() for x in lines if x.strip().startswith("want=")]
    assert len(z)==1,z
    p=re.fullmatch(r"want=\(ts\[j:j\+512\]-(\d+)\*tr\.H1\)\[:,None\]-60\*np\.arange\((\d+),-1,-1\)",z[0])
    if not p:raise ValueError("unrecognized clock, inspect manually")
    h,n=map(int,p.groups());return z[0],h,n
def run():
    out={}
    for i in range(1316,1327):
        p,=ROOT.glob(f"*_{i}.py");b=p.read_bytes()
        z,h,n=read_clock(b.decode().splitlines())
        lead=h*HOUR-HOUR
        assert lead>0 and n in (180,192)
        assert f"H1-{i}" in b.decode()
        assert "np.array_equal(ts[ii],t)" in b.decode()
        th=hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
        out[i]=dict(source=str(p),source_blob_sha1=th,expression=z,lead_seconds=lead,minutes=n)
    bad_rejected=False
    try: read_clock([out[1316]["expression"].replace("3*tr.H1","5*60")])
    except ValueError:bad_rejected=True
    assert bad_rejected and len(out)==11
    return dict(n=len(out),rows=out,leak_test_passed=bad_rejected,fit=False)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
