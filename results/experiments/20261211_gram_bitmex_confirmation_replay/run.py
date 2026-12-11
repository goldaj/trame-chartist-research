from bisect import bisect_left
import csv,gzip,sys,json
from decimal import Decimal
M=60000000
def sign(x,y):return int(x>y)-int(x<y)
def read(pth):
    ts=[];vals=[];last=None;ch=[None]*3
    with gzip.open(pth,"rt") as f:
        for x in csv.DictReader(f):
            t=int(x["local_timestamp"])
            assert 0<t<1640995200*1000000
            v=tuple(Decimal(x[k]) for k in ("mark_price","index_price","open_interest"))
            assert all(x>0 for x in v)
            for i,y in enumerate(v):
                if last is not None and y!=last[i]:ch[i]=t
            vals.append((v,tuple(ch)));ts.append(t);last=v
    assert ts==sorted(ts)
    return ts,vals
def signals(ts,v):
    x={}; delta={}
    for o in range(ts[0]//M*M+M,ts[-1]+1,M):
        i=bisect_left(ts,o)-1
        if not (i>=0 and 0<o-ts[i]<=M):continue
        row,ch=v[i]
        if all(y is not None and o-y<=15*M for y in ch):x[o]=row
        if o in x and o-M in x:
            m,p,n=x[o]; m0,p0,n0=x[o-M]
            delta[o]=(sign(m*p0,m0*p),sign(n,n0))
    return delta
def parse(x):
    out={}; pending=None; prev=0
    for o,(p,c) in x.items():
        if p is None:
            pending=None;prev=0;continue
        if not p or pending and (p!=pending[0] or o-pending[1]>3*M):pending=None
        if p and p!=prev:pending=(p,o)
        if pending and o>pending[1] and c==pending[0]:
            out[o]=(p,(o-pending[1])//M);pending=None
        prev=p
    return out
for p in sys.argv[1:]:
    ts,v=read(p); d=signals(ts,v)
    O=range(min(d),max(d)+M,M)
    a={o:(d[o][0],d[o][1]) if o in d and o-M in d else (None,None) for o in O}
    b={o:(d[o][0],d[o-M][1]) if o in d and o-M in d else (None,None) for o in O}
    A=parse(a);B=parse(b)
    for o in list(O)[::60]:
        j=bisect_left(ts,o)
        pref=signals(ts[:j],v[:j])
        assert all(d[k]==v for k,v in pref.items())
        assert parse({t:x for t,x in a.items() if t<o})=={t:x for t,x in A.items() if t<o}
    print(json.dumps(dict(minutes=sum(x[0] is not None for x in a.values()),fresh=len(A),late=len(B),both=len(set(A)&set(B)),fresh_hours=len({o//(60*M) for o in A}),late_hours=len({o//(60*M) for o in B}))))
