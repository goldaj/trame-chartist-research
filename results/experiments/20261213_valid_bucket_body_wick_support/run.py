from pathlib import Path
from datetime import datetime
import csv,gzip,hashlib,sys,json
from decimal import Decimal
from functools import lru_cache
from itertools import permutations
import numpy as np

def s(x):return int(x>0)-int(x<0)
def det(a,b):return a[0]*b[1]-a[1]*b[0]
@lru_cache(None)
def cut(W):
    a=b=g=h=j=0
    z=[0,0,0]; dd=[0]
    for i,(x,y) in enumerate(W):
        g+=a*y-b*x; a+=x;b+=y;h+=abs(x*y);j+=x*y
        if i:dd.append(-2*det(W[i-1],W[i]))
        if i<2 or abs(a)>1 or abs(b)>1:continue
        for k,ok in enumerate((g+j!=0,abs(g)>h,g-h+min(dd)>0 or g+h+max(dd)<0)):
            if ok and not z[k]: z[k]=i+1
    assert not z[2] or 0<z[1]<=z[2]
    return tuple(z)
@lru_cache(None)
def expected(H):
    P=set(permutations(H))
    return tuple(sum(bool(cut(w)[k]) for w in P)/len(P) for k in range(3))

def run(minute,ref):
    assert hashlib.sha256(Path(minute).read_bytes()).hexdigest()=="3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as z:
        ok=(z["t"]>=1609459200)&(z["t"]<1640995200)
        t,y,q,p=[z[k][ok] for k in ("t","y","cut","prior")]
    assert len(t)==8760 and (t%3600==0).all() and (np.diff(t)==3600).all()
    y=y.astype(bool);correct=(q>p)==y;w=100*np.where(y,.5/y.sum(),.5/(~y).sum())
    need={u for e in t-3900 for u in range(int(e)-240,int(e)+1,60)}
    A={}; last=0
    with gzip.open(minute,"rt") as f:
        rd=csv.reader(f)
        assert next(rd)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in rd:
            ts=int(datetime.fromisoformat(row[0]).timestamp())+60
            if ts>=1640995200:break
            assert row[0].endswith("+00:00") and ts%60==0 and ts>last
            last=ts
            if ts not in need:continue
            o,hi,lo,c,v=map(Decimal,row[1:6])
            assert lo<=min(o,c)<=max(o,c)<=hi and v>=0
            A[ts]=(s(c-o),s((hi-max(o,c))-(min(o,c)-lo))) if v else (0,0)
    actual=np.zeros((len(t),3)); exp=np.zeros_like(actual);support=0
    for i,e in enumerate(t-3900):
        W=tuple(A.get(u) for u in range(int(e)-240,int(e)+1,60))
        if None in W:continue
        support+=1
        actual[i]=np.array(cut(W))>0;exp[i]=expected(tuple(sorted(W)))
    base=float(w@correct)
    def agg(v):
        err=v*(~correct)
        return dict(n=float(sum(v)), errors=[float(sum(err[y==k])) for k in (0,1)],oracle_pct=base+float(w@err))
    print(json.dumps(dict(n=len(t),complete=support,base=base,arms={k:dict(actual=agg(actual[:,i]),permuted=agg(exp[:,i])) for i,k in enumerate(("imposed","atomic","swap"))}),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
