from collections import defaultdict
from datetime import datetime,timezone
from hashlib import sha256
from itertools import groupby,product
from decimal import Decimal
import csv, io, json, zipfile, sys
from pathlib import Path
FIVE=300000
PIN={1:"730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145",
     15:"5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455"}

def archive(path,PIN,START):
    assert sha256(Path(path).read_bytes()).hexdigest()==PIN
    series=defaultdict(lambda:([],[]))
    i0=t0=0;n=0
    with zipfile.ZipFile(path) as z:
        names=z.namelist();assert len(names)==1
        with z.open(names[0]) as blob:
            for i,p,v,q,t,*_ in csv.reader(io.TextIOWrapper(blob,encoding="utf-8")):
                if i.lower() in ("id","trade_id"):continue
                t=int(t);i=int(i)
                assert i>i0 and t>=t0 and START<=t<START+FIVE*288
                if n:assert i==i0+1
                n+=1;i0,t0=i,t
                a,b=series[(t-START)//FIVE]
                scaled=Decimal(p)*10**8
                assert scaled==int(scaled) and scaled>0
                a.append(t);b.append(int(scaled))
    return series,n


def packets(t,p):
    return [(g,max(q),min(q)) for g,h in groupby(zip(t,p),lambda z:z[0]) for q in [[v for _,v in h]]]

def skyline(P):
    h=l=None
    for t,b,a in P:
        x=b if h is None or b>h else None
        y=a if l is None or a<l else None
        if x is not None:h=x
        if y is not None:l=y
        if x is not None or y is not None:yield (t,x,y)

def query(P,lo,hi,scale=1):
    for t,h,l in P:
        mask=int(h is not None and h*scale>=hi)|2*int(l is not None and l*scale<=lo)
        if mask:return t,mask
    return None,0

def test():
    n=0
    for w in product(range(4),repeat=6):
        P=packets([0,0,1,1,2,2],w);S=list(skyline(P))
        for lo,hi in product(range(-1,5),repeat=2):
            if lo>=hi:continue
            assert query(P,lo,hi)==query(S,lo,hi);n+=1
        for k in range(1,len(P)+1):
            assert list(skyline(P[:k]))==[r for r in S if r[0]<=P[k-1][0]]
    x=[100,102,98,96,104,101];y=[100,98,102,96,104,101]
    key=lambda w:(w[0],w[-1],max(w),min(w),w.index(max(w)),w.index(min(w)))
    assert key(x)==key(y)
    assert query(packets(range(6),x),99,101)==(1,1)
    assert query(packets(range(6),y),99,101)==(1,2)
    return n

def run(path,day):
    start=int(datetime(2021,11,day,tzinfo=timezone.utc).timestamp()*1000)
    d,n=archive(path,PIN[day],start)
    result={bp:dict(exits=0,both=0,shortcut_wrong=0,shortcut_overclaims=0) for bp in (1,5,10,20)}
    raw=stored=checks=0
    cohort=[k for k in range(1,288) if k in d and k-1 in d]
    for k in cohort:
        q=d[k-1][1][-1];P=packets(*d[k]);S=list(skyline(P))
        raw+=len(P);stored+=len(S)
        g,h,l=zip(*P);mx=max(h);mn=min(l)
        ever_high=g[h.index(mx)];ever_low=g[l.index(mn)]
        for bp,V in result.items():
            lo,hi=q*(10000-bp),q*(10000+bp)
            t,y=query(P,lo,hi,10000);assert (t,y)==query(S,lo,hi,10000);checks+=1
            V["exits"]+=int(bool(y))
            if mx*10000>=hi and mn*10000<=lo:
                V["both"]+=1
                guess=1 if ever_high<ever_low else 2 if ever_low<ever_high else 3
                V["shortcut_wrong"]+=int(y in (1,2) and guess in (1,2) and guess!=y)
                V["shortcut_overclaims"]+=int(y==3 and guess in (1,2))
    return dict(trades=n,windows=len(cohort),packets=raw,record_packets=stored,checks=checks,by_threshold=result,sha=PIN[day])
if __name__=="__main__":
    print(json.dumps(dict(synthetic=test(),nov01=run(sys.argv[1],1),nov15=run(sys.argv[2],15)),indent=2))
