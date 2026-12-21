import hashlib
import itertools as it
import json
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
import sys

base = 1539561600
root = Path(sys.argv[1])
expected = {
 "60.json":"d72069bc238d8983b47c4bc216203375b82bab52e66c6633fb75c66607aa6b9e",
 "3600.json":"3f9867341e9f5d26d95e4f9673ecf8934aed04eada81b1dcceb350111ac80321",
}
hashes={}
def read(path,step,n):
    raw=(root/path).read_bytes()
    hashes[path]=hashlib.sha256(raw).hexdigest()
    assert hashes[path]==expected[path]
    data=json.loads(raw)["data"]
    assert data["pair"].upper().replace("/","")=="BTCUSD"
    rows=[(int(b["timestamp"]),tuple(D(b[k]) for k in ("open","high","low","close","volume"))) for b in data["ohlc"]]
    grid=list(range(base,base+step*n,step))
    assert [t for t,q in rows]==grid
    if step==60: assert [t for t,q in rows[:11]+rows[12:]]!=grid
    return rows
m=read("60.json",60,480)
h=dict(read("3600.json",3600,8))
def checks(b):
    o,hi,lo,c,v = zip(*b)
    assert all(lo0 <= min(o0,c0) <= max(o0,c0) <= hi0 and vol>=0 for o0,hi0,lo0,c0,vol in b)
    return (c[0],max(c),min(c),c[-1]), (o[0],max(hi),min(lo),c[-1],sum(v))
def rhythm(b):
    cs = [x[3] for x in b]
    signs = ((x>y)-(x<y) for y,x in zip(cs,cs[1:]))
    return max((len(tuple(g)) for k,g in it.groupby(signs) if k), default=0)
def reconstruct(o0,gaps,forms):
    p = o0
    out=[]
    for gap,(d,u,l,v) in zip(gaps,forms,strict=True):
        o = p+gap
        c = o+d
        out.append((o,max(o,c)+u,min(o,c)-l,c,v))
        p=c
    return out
n = Counter()
for k in range(8):
    raw = [b for _,b in m[k*60:(k+1)*60]]
    a0,b0 = checks(raw)
    if b0 != h[base+k*3600]:
        n["hours_incompatible"]+=1
        for label,x,y in zip("OHLTV",b0,h[base+k*3600]):
            if x!=y: n["mismatch_"+label]+=1
        continue
    n["hours_matched"]+=1
    gaps = [D(0)] + [now[0]-prev[3] for prev,now in zip(raw,raw[1:])]
    assert len(gaps)==60
    n["matched_hours_with_gaps"] += int(any(gaps))
    forms=[(c-o,hi-max(c,o),min(c,o)-lo,v) for o,hi,lo,c,v in raw]
    start=raw[0][0]
    assert reconstruct(start,gaps,forms)==raw
    r0=rhythm(raw)
    for i in range(59):
        if forms[i]==forms[i+1]:
            n["identical"]+=1
            continue
        moved=forms[:]
        moved[i],moved[i+1]=moved[i+1],moved[i]
        test=reconstruct(start,gaps,moved)
        a1,b1=checks(test)
        assert b1[-1]==b0[-1] and test[-1][3]==raw[-1][3]
        assert [x[0]-y[3] for y,x in zip(test,test[1:])]==gaps[1:]
        case = f"A{int(a0==a1)}B{int(b0==b1)}"
        n[case]+=1
        if rhythm(test)!=r0:n["changed_"+case]+=1
        if b0==b1 and (not forms[i][-1] or not forms[i+1][-1]):n["accepted_B_zero_volume"]+=1
        moved[i],moved[i+1]=moved[i+1],moved[i]
        assert moved==forms and reconstruct(start,gaps,moved)==raw
assert n["hours_incompatible"]+n["hours_matched"]==8
assert sum(n[x] for x in ("A0B0","A0B1","A1B0","A1B1","identical"))==59*n["hours_matched"]
print(json.dumps(dict(counts=n, hashes=hashes),sort_keys=True))

