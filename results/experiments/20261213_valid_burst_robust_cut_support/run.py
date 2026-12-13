from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import json
@lru_cache(None)
def tests(w):
    n=len(w);s=sum(w);k=n//3
    if n<6 or not s or -1 not in w or 1 not in w:return (False,False,False)
    u=1 if s>0 else -1
    signed=[u*x for x in w];A=u*s
    maximum=max(sum(signed[i:i+j]) for j in range(1,k+1) for i in range(n-j+1))
    first=A>max(signed)
    burst=A>maximum
    worst=sum(sorted((a for a in signed if a>0),reverse=True)[:k])
    arbitrary=A>worst
    def direct(choices):return all(u*sum(w[i] for i in range(n) if i not in choice)>0 for choice in choices)
    assert burst==direct(range(i,i+j) for j in range(1,k+1) for i in range(n-j+1))
    assert arbitrary==direct(chain(n,k))
    assert not arbitrary or burst
    assert not burst or first
    return first,burst,arbitrary
def chain(n,k):
    for j in range(1,k+1): yield from combinations(range(n),j)
def first(w):
    return tuple(next((i for i in range(6,len(w)+1) if tests(w[:i])[j]),0) for j in range(3))

import numpy as np,sys,csv,gzip,hashlib
from pathlib import Path
from datetime import datetime
def run(minute,ref):
    assert hashlib.sha256(Path(minute).read_bytes()).hexdigest()=="3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as z:
        ok=(z["t"]>=1609459200)&(z["t"]<1640995200)
        t,y,q,p=[z[k][ok] for k in ("t","y","cut","prior")]
    assert len(t)==8760 and (t%3600==0).all() and (np.diff(t)==3600).all()
    y=y.astype(bool);correct=(q>p)==y;weight=100*np.where(y,.5/y.sum(),.5/(~y).sum())
    a={};last=0
    with gzip.open(minute,"rt") as f:
        rd=csv.reader(f)
        assert next(rd)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in rd:
            ts=int(datetime.fromisoformat(row[0]).timestamp())+60
            if ts>=1640995200:break
            assert row[0].endswith("+00:00") and ts%60==0 and ts>last
            last=ts;o,c,v=map(float,(row[1],row[4],row[5]))
            a[ts]=0 if not v else int(c>o)-int(c<o)
    den=Counter();num=Counter()
    def hist(w):return (w.count(-1),w.count(0),w.count(1))
    for w in product((-1,0,1),repeat=9):
        key=hist(w);den[key]+=1;num[key]+=tests(w)[1]
    sel=np.zeros((len(t),4),int);all9=np.zeros(len(t),bool);match=np.zeros(len(t));complete=0
    perm=(0,2,4,6,8,1,3,5,7)
    for i,end in enumerate(t-3900):
        w=tuple(a.get(u,9) for u in range(int(end)-480,int(end)+1,60))
        if 9 in w:continue
        complete+=1;sel[i,:3]=first(w);sel[i,3]=first(tuple(w[j] for j in perm))[1]
        all9[i]=tests(w)[1];h=hist(w);match[i]=num[h]/den[h]
    def obj(m):
        e=m*(~correct)
        return dict(n=float(sum(m)),errors=[float(sum(e[y==k])) for k in (0,1)], oracle_pct=float(weight@correct+weight@e))
    out=dict(complete=complete,n=len(t),cut_pct=float(weight@correct),
             full_length=obj(all9),histogram_expected=obj(match),
             same_first_cut=int(((sel[:,1]>0)&(sel[:,1]==sel[:,3])).sum()),
             both_first=int(((sel[:,1]>0)&(sel[:,3]>0)).sum()),
             arms={k:obj(sel[:,j]>0) for j,k in enumerate(("unit","burst","arbitrary","permuted"))})
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(*sys.argv[1:])
