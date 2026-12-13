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
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as z:
        ok=(z["t"]>=1609459200)&(z["t"]<1640995200)
        t,y,q,p=[z[k][ok] for k in ("t","y","additive","prior")]
    assert len(t)==365 and (t%86400==0).all() and (np.diff(t)==86400).all()
    y=y.astype(bool);correct=(q>p)==y;w=100*np.where(y,.5/y.sum(),.5/(~y).sum())
    orig=t-86400
    need={u for e in orig for u in range(int(e)-6*3600+60,int(e)-3600+1,60)}
    need.update(u for e in orig-300 for u in range(int(e)-240,int(e)+1,60))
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
            A[ts]=(o,hi,lo,c,v)
    def word(o,step,delay):
        end=o-delay
        assert end<=o and end%step==0
        out=[]
        for u in range(end-4*step,end+1,step):
            pack=[A.get(z) for z in range(u-step+60,u+1,60)]
            if None in pack:return None
            if not any(z[4]>0 for z in pack):
                out.append((0,0));continue
            opening=pack[0][0];closing=pack[-1][3]
            hi=max(z[1] for z in pack);lo=min(z[2] for z in pack)
            out.append((s(closing-opening),s((hi-max(opening,closing))-(min(opening,closing)-lo))))
        return tuple(out)
    actual=np.zeros((2,len(t),3)); exp=np.zeros_like(actual);support=0
    for i,o in enumerate(orig):
        W=(word(int(o),60,300),word(int(o),3600,3600))
        if None in W:continue
        support+=1
        for j,z in enumerate(W):
            actual[j,i]=np.array(cut(z))>0;exp[j,i]=expected(tuple(sorted(z)))
    base=float(w@correct)
    def agg(v):
        err=v*(~correct)
        return dict(n=float(sum(v)), errors=[float(sum(err[y==k])) for k in (0,1)],oracle_pct=base+float(w@err))
    def arm(i):return dict(cuts={k:dict(actual=agg(actual[i,:,j]),permuted=agg(exp[i,:,j])) for j,k in ((1,"atomic"),(2,"swap"))})
    joint={name:dict(either=agg(actual[:,:,j].any(0)),both=agg(actual[:,:,j].all(0))) for j,name in ((1,"atomic"),(2,"swap"))}
    print(json.dumps(dict(n=len(t),complete=support,base=base,M1=arm(0),H1=arm(1),joint=joint),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
