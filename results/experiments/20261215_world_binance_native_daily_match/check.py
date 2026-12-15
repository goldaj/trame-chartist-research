from pathlib import Path
import sys,hashlib,zipfile,csv,io,json
from decimal import Decimal
from collections import Counter
mp,B,E,*dirs=map(Path,sys.argv[1:])
pins=['c4a4fd3a75f3fba36751b1b131e1627792dd9a9f574a46934a73abc2bb104cb5',
      '804d03af291247826f76db51f898a87dc76fbe512a754abfa635541389415a41',
      'dd1c3577e0a5cdfd055603c4084ca2b5976ea56b7bfe12456a4a1b866d32a1ac']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (mp,B,E)]==pins
H=3600000;D=24*H;BASE=1577836800000;END=1640995200000
def native(f):
    m={};bad=set()
    for row in json.loads(f.read_bytes()):
        o,c=int(row[0]),int(row[6])
        assert o%D==0 and BASE<=o<END and o not in m and o not in bad and int(row[8])>=0
        if c==o+D-1:m[o]=Decimal(row[4])
        else:bad.add(o)
    assert all(v>0 for v in m.values())
    return m,bad
raw={}
for z in mp.read_text().splitlines():
    sha,n=z.split()
    src=[d/n for d in dirs if (d/n).is_file() and (d/(n+'.CHECKSUM')).is_file()][0]
    assert hashlib.sha256(src.read_bytes()).hexdigest()==sha and (src.parent/(n+'.CHECKSUM')).read_text().split()[0]==sha
    M=raw.setdefault(n.split('-')[0],{})
    with zipfile.ZipFile(src) as f:
        csv0=csv.reader(io.TextIOWrapper(f.open(f.namelist()[0]),encoding='ascii'))
        for r in csv0:
            o,c=int(r[0]),int(r[6]);assert o%H==0 and BASE<=o<END and o not in M
            M[o]=Decimal(r[4]) if c==o+H-1 else None
exp=set(range(BASE,END,D))
G={};E0={};E1={}
for p,f in [('BTCUSDT',B),('ETHUSDT',E)]:
    N,invalid=native(f);A=raw[p]
    groups={};compar=Counter();sign=Counter();last={};clean=set()
    for d in sorted(exp):
        q=A.get(d+23*H)
        k='complete_h1' if all(A.get(d+i*H) is not None for i in range(24)) else 'partial_valid_last' if q is not None else 'no_valid_last'
        if k=='complete_h1':clean.add(d)
        if q is not None:last[d]=q
        X=groups.setdefault(k,Counter());X['days']+=1
        if d in N:X['native_valid']+=1
        if q is not None and d in N:
            X['paired']+=1
            X['same']+=int(q==N[d])
            if q!=N[d]:compar[k]+=1
    E0[p]=clean;E1[p]=set(N)
    G[p]=dict(n_valid=len(N),n_missing=len(exp-set(N)-invalid),n_irregular=len(invalid),
        daily=groups,mismatches=compar)
def eligible(a):
    s=set(d for d in a if d+D<END)
    return sum(all(t-i*D in s for i in range(25)) for t in s)
C0=set.intersection(*E0.values());C1=set.intersection(*E1.values())
print(json.dumps(dict(pins=pins,by_pair=G,n_expected=len(exp),closes_h1_strict=len(C0),closes_d1_native=len(C1),
      added_days=len(C1-C0),window_H1=eligible(C0),window_D1=eligible(C1)),indent=2))
