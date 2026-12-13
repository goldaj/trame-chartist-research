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
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as z:
        ok=(z["t"]>=1609459200)&(z["t"]<1640995200)
        t,y,q,p=[z[k][ok] for k in ("t","y","additive","prior")]
    assert len(t)==365 and (t%86400==0).all() and (np.diff(t)==86400).all()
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
            a[ts]=(o,c,v)
    den=Counter();num=Counter()
    def hist(w):return (w.count(-1),w.count(0),w.count(1))
    for w in product((-1,0,1),repeat=9):
        key=hist(w);den[key]+=1;num[key]+=tests(w)[1]
    def sign(z):
        return 0 if all(not r[2] for r in z) else int(z[-1][1]>z[0][0])-int(z[-1][1]<z[0][0])
    def word(o,dt,delay):
        end=o-delay
        assert end<=o and end%dt==0
        out=[]
        for u in range(end-8*dt,end+1,dt):
            z=[a.get(v) for v in range(u-dt+60,u+1,60)]
            if None in z:return None
            out.append(sign(z))
        return tuple(out)
    def obj(m):
        e=m*(~correct)
        return dict(n=float(sum(m)),errors=[float(sum(e[y==k])) for k in (0,1)],oracle_pct=float(weight@correct+weight@e))
    sel=np.zeros((2,len(t),4),int);all9=np.zeros((2,len(t)),bool);match=np.zeros((2,len(t)))
    complete=np.zeros((2,len(t)),bool);perm=(0,2,4,6,8,1,3,5,7)
    for i,o in enumerate(t-86400):
        ww=(word(int(o),60,300),word(int(o),3600,0))
        for j,w in enumerate(ww):
            complete[j,i]=w is not None
        if None in ww:continue
        for j,w in enumerate(ww):
            sel[j,i,:3]=first(w);sel[j,i,3]=first(tuple(w[z] for z in perm))[1]
            all9[j,i]=tests(w)[1];h=hist(w);match[j,i]=num[h]/den[h]
    def output(j):
        return dict(complete=int(complete[j].sum()),full_length=obj(all9[j]),
             histogram_expected=obj(match[j]),
             arms={k:obj(sel[j,:,i]>0) for i,k in enumerate(("unit","burst","arbitrary","permuted"))})
    f=sel[:,:,1]>0
    out=dict(n=len(t),common=int(complete.all(0).sum()),twin_pct=float(weight@correct),
             M1=output(0),H1=output(1),union=obj(f.any(0)),intersection=obj(f.all(0)))
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(*sys.argv[1:])
