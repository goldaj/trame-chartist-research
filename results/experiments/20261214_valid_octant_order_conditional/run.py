from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
PINS={"BTCUSDT-1h-2021-01.zip":"a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e","BTCUSDT-1h-2021-02.zip":"8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018","BTCUSDT-1h-2021-03.zip":"748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d","BTCUSDT-1h-2021-04.zip":"e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74","BTCUSDT-1h-2021-05.zip":"728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc","BTCUSDT-1h-2021-06.zip":"9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac","BTCUSDT-1h-2021-07.zip":"993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9","BTCUSDT-1h-2021-08.zip":"5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be","BTCUSDT-1h-2021-09.zip":"0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07","BTCUSDT-1h-2021-10.zip":"8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291","BTCUSDT-1h-2021-11.zip":"64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940","BTCUSDT-1h-2021-12.zip":"b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa","ETHUSDT-1h-2021-01.zip":"01d6bb8175fb847a256ca1cc14dce06194a86c740d7edc951a5d2835aba9b577","ETHUSDT-1h-2021-02.zip":"f2e871ec862f36045bfa06a05210832d6b772a101a62b18bc7acddf906083b44","ETHUSDT-1h-2021-03.zip":"64d15bc69f1788ccfa775cea47bf2f614a2ccb4eccf66257f512c8cd99d497ad","ETHUSDT-1h-2021-04.zip":"299b928009158743a92860a66c75ba898243ecbdfa8ef9b346c0a7fd553bcbff","ETHUSDT-1h-2021-05.zip":"56707e7dbceacc194a6ecd31ea2b2a75a5c5f428182e63055217188c7e47c89d","ETHUSDT-1h-2021-06.zip":"e5244f5f095543d47d24a617c67292cf5daf95cc403407f5fff2fbd394580512","ETHUSDT-1h-2021-08.zip":"9e390848fe76625e72b8f4eac86d405ed33c79ca9d79d9af14266c54d9d215af","ETHUSDT-1h-2021-09.zip":"c10a61248a5c92280e35beadcfdf33220fdc0561ab1973893a4fe5a3335d3b78","ETHUSDT-1h-2021-10.zip":"332cdaac0de88dd2452c0ed2561f86e99ebba6f89d9db69b35aa9f52acafe805","ETHUSDT-1h-2021-11.zip":"fc8093a34678bd6ce4436c411127a69f245b2d5cfa6208aee67ffda504a70664","ETHUSDT-1h-2021-12.zip":"7cec67435b94112e7d1a8ec45b4d0167735102d12cb8649699aedf5018b09a80","ETHUSDT-1h-2021-07.zip":"7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241"}
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def grid_zips(path,ticker):
    T={};bad=0;prev=0
    for name,h in sorted(PINS.items()):
        if not name.startswith(ticker+"-"):continue
        p=Path(path)/name;verify(p,h);m=int(name[-6:-4]);lo=B(2021,m);hi=B(2021,m+1) if m<12 else B(2022)
        with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv")) as f:
            for r in csv.reader(f):
                t=int(r[0]);assert t%3600000==0 and lo<=t//1000<hi and t>prev;prev=t
                if int(r[6])!=t+3599999:bad+=1;continue
                T[t//1000+3600]=Decimal(r[4])
    return T,bad
def sgn(a,b):return int(a>b)-int(a<b)

RAY=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
IDX={r:i for i,r in enumerate(RAY)}
def flags(m):
    q=[i for i in range(8) if m&(1<<i)]
    if not q:return False,False
    hull=max(n-j for j,n in zip(q,q[1:]+[q[0]+8]))<4
    ext=all({-1,1}<={RAY[i][k] for i in q} for k in (0,1))
    assert not hull or ext
    return hull,ext
FLAGS=[flags(m) for m in range(256)]
def encode(ts):
    m=0;a=b=None
    sumx=0;dis=0
    for i,(x,y) in enumerate(ts,1):
        if (x,y)!=(0,0):m|=1<<IDX[x,y]
        sumx+=x;dis+=x if x*y<0 else 0
        hull,ext=FLAGS[m]
        if ext and b is None:b=(i,dis/i)
        if hull and a is None:a=(i,dis/i,sumx/i)
        if a is not None:break
    return a,b
assert encode([RAY[i] for i in (0,2,5,0)])[0][0]==3
assert encode([RAY[i] for i in (0,2,0,5)])[0][0]==4
assert encode([RAY[i] for i in (1,3,7)])[0] is None
from math import comb
from itertools import permutations
from functools import lru_cache

DIAG={1,3,5,7}
@lru_cache(None)
def law(counts):
    n=sum(counts)
    if min(counts)==0:return None
    def cdf(k):
        a=0
        for m in range(16):
            ban=sum(c for j,c in enumerate(counts) if (m>>j)&1)
            a+=(-1)**m.bit_count()*(comb(n-ban,k) if n-ban>=k else 0)
        return a/comb(n,k)
    return tuple(cdf(k) for k in range(n+1))
def first(w):
    s=set()
    for i,x in enumerate(w,1):
        if x in DIAG:s.add(x)
        if len(s)==4:return i
cc=(3,2,2,1); z=tuple(x for x,c in zip(sorted(DIAG),cc) for _ in range(c))
P=Counter(first(w) for w in permutations(z))
assert all(abs(sum(v for i,v in P.items() if i<=k)/40320-law(cc)[k])<1e-12 for k in range(9))
def main(data):
    X,bx=grid_zips(data,"BTCUSDT");Y,by=grid_zips(data,"ETHUSDT")
    all_metrics={}
    for h,delta in ((3600,3600),(86400,14400)):
        out=Counter();seen=Counter();expected=Counter()
        for t in range(B(2021),B(2022),h):
            end=t-h-delta;q=list(range(end-8*delta,end+1,delta))
            if not all(j in X and j in Y for j in range(q[0],end+1,3600)):continue
            ts=[(sgn(X[j],X[i]),sgn(Y[j],Y[i])) for i,j in zip(q,q[1:])]
            w=[IDX.get(x,8) for x in ts]
            a,_=encode(ts);v=first(w);f=a[0] if a else None
            out["complete"]+=1;out["with_axis_or_silence"]+=not set(w)<=DIAG
            out["strict_closures"]+=f is not None
            out["changed_without_axis"]+=f!=v
            out["closures_lost_without_axis"]+=f is not None and v is None
            out["closures_delayed_without_axis"]+=f is not None and v is not None and f<v
            assert v is None or f is not None and f<=v
            if set(w)<=DIAG and v is not None:
                out["matched"]+=1
                dist=law(tuple(w.count(x) for x in sorted(DIAG)))
                assert dist[0]==0 and dist[-1]==1
                seen[v]+=1
                for j in range(4,9):expected[j]+=dist[j]-dist[j-1]
        assert out["matched"]>0
        all_metrics[h]=dict(counts=out,observed=seen,permutation_expected=expected,observed_mean=sum(k*v for k,v in seen.items())/out["matched"],permutation_mean=sum(k*v for k,v in expected.items())/out["matched"])
    print(json.dumps(all_metrics,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
