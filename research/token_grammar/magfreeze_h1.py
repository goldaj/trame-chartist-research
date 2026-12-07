"""Audit GFZ yearly WDC archives as a potential unrelated negative control."""
import calendar
from collections import Counter
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import sys

PROTOCOL="51f92ede48ff177be92f7b22ab32084dc606dbc0"

def third(token):
    k=int(token)
    if k==-1: return None
    digit=k%10
    if not (0<=k<=90 and digit in (0,3,7)): raise ValueError(f"invalid WDC Kp: {k}")
    return 3*(k//10)+(0,3,7).index(digit)

def load(p,year):
    raw=p.read_bytes()
    if not 0<len(raw)<=32768: raise ValueError("unexpected archive size")
    header=raw.decode("ascii").splitlines()
    if sum(s.startswith("#") for s in header)!=10: raise ValueError("unexpected header")
    lines=[s for s in header if not s.startswith("#") and s.strip()]
    start=date(year,1,1)
    if len(lines)!=365+calendar.isleap(year): raise ValueError("unexpected day count")
    data=[]
    for i,line in enumerate(lines):
        if len(line)<28: raise ValueError("short record")
        d=date(2000+int(line[:2]),int(line[2:4]),int(line[4:6]))
        if d!=start+timedelta(days=i): raise ValueError(f"unexpected date {d}")
        data.extend(third(line[j:j+2]) for j in range(12,28,2))
    return raw,data

def check():
    assert third("17")==5 and third("-1") is None
    try: third("16")
    except ValueError: pass
    else: raise AssertionError("incorrectly valid")

def main(out):
    check()
    origin=out.parent/"private"
    a,n=load(origin/"now.wdc",2019)
    b,d=load(origin/"def.wdc",2019)
    joint=[(x,y) for x,y in zip(n,d) if x is not None and y is not None]
    assert joint
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_now_sha256=sha256(a).hexdigest(),source_def_sha256=sha256(b).hexdigest(),
        intervals=len(n),now_missing=n.count(None),def_missing=d.count(None),overlap=len(joint),
        diff_thirds_hist=dict(Counter(x-y for x,y in joint)),
        max_abs_diff_thirds=max(abs(x-y) for x,y in joint),
        storm_counts={f"now_{a}_def_{b}":sum((x>=15)==a and (y>=15)==b for x,y in joint)
                      for a in (False,True) for b in (False,True)})
if __name__=="__main__":
    out=Path(sys.argv[1])
    out.write_text(json.dumps(main(out),sort_keys=True,indent=2)+"\n")
