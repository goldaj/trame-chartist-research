import csv, hashlib, io, json, pathlib, sys, zipfile
from collections import Counter
from decimal import Decimal
P=[pathlib.Path(x) for x in sys.argv[1:]]
def sha(p):
    d=hashlib.sha256(p.read_bytes()).hexdigest()
    assert d==pathlib.Path(str(p)+'.CHECKSUM').read_text().split()[0]
    return d
def units(x):
    y=Decimal(x)*10**8
    assert y==int(y)
    return int(y)
def rows(p):
    with zipfile.ZipFile(p) as z, z.open(z.namelist()[0]) as r:
        yield from csv.reader(io.TextIOWrapper(r))
shas=[sha(p) for p in P]
raw={}; counters=Counter(); last=None; t0=1635724800
for r in rows(P[0]):
    t=int(r[4])//1000
    assert t0<=t<t0+86400 and (last is None or t>=last)
    last=t;v=units(r[2])
    assert v>0 and r[5] in ('True','False')
    x=raw.setdefault(t,[0,0,0])
    x[0]+=1;x[1]+=v;x[2]+=v*(r[5]=='False')
seen=set()
for r in rows(P[1]):
    ms=int(r[0]); t=ms//1000
    assert ms%1000==0 and t0<=t<t0+86400 and int(r[6])==ms+999 and t not in seen
    seen.add(t)
    c=[int(r[8]),units(r[5]),units(r[9])]
    x=raw.get(t,[0,0,0])
    for key,u,v in zip(('count','vol','buy'),c,x):
        counters['mismatch_'+key]+=int(u!=v)
    counters['mixed']+=int(0<c[2]<c[1])
    counters['mixed_mismatch']+=int((0<c[2]<c[1]) != (0<x[2]<x[1]))
    counters['empty_matched']+=int(c==x==[0,0,0])
print(json.dumps(dict(rows=len(seen),raw_nonempty=len(raw),raw_trades=sum(x[0] for x in raw.values()),missing_raw=len(raw.keys()-seen),missing_grid=86400-len(seen),raw_bytes=P[0].stat().st_size,kline_bytes=P[1].stat().st_size,sha256=shas,**counters),sort_keys=True))
