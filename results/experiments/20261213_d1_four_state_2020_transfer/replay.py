from collections import Counter
import csv,gzip,hashlib,json,sys
from fractions import Fraction
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
import numpy as np
B=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
E=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
H=86400
def verify(f,d):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==d

from statistics import median
def read_market(path):
    verify(path,PIN)
    tape={};a=[];hour=None;prev=0
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B<=t<E and t%60==0 and t>prev;prev=t
            if t//H!=hour:hour=t//H;a=[]
            a.append((t,Decimal(x["open"]),Decimal(x["close"]),Decimal(x["volume"])))
            if t%H==H-60 and len(a)==1440 and a[0][0]==t-(H-60):
                vals=[]
                for l in (60,360,1440):
                    z=a[-l:];op,cl=z[0][1],z[-1][2]
                    if op<=0 or sum(j[3] for j in z)<=0:break
                    vals.append(Fraction(cl-op)/Fraction(op))
                if len(vals)==3:tape[t+60]=vals
    market={}
    for t,xx in tape.items():
        prev=[tape.get(t-j*H) for j in range(1,25)]
        if any(v is None for v in prev):continue
        scales=[median(abs(v[j]) for v in prev) for j in range(3)]
        if min(scales)<=0:continue
        seq=[]
        for x,s in zip(xx,scales):
            a=abs(x)/s
            state=int(x>0)+2*int(a>=1)
            seq.append(0 if x==0 else 15^(1<<(state^3)))
        market[t]=seq
    return market
def parse(x,U=15):
    M=[U]*3
    for i,seq in enumerate(x,1):
        for j,m in enumerate(seq):M[j]&=m
        if not all(M):return (i,1)
        if not all(M[u]&M[v] for u,v in ((0,1),(0,2),(1,2))):return (i,2)
        if not M[0]&M[1]&M[2]:
            return (i,3)
    return (0,0)
def main(feed,ref,year):
    global B,E,PIN
    YR=int(year); assert YR in (2020,2021)
    B=int(datetime(YR,1,1,tzinfo=timezone.utc).timestamp()); E=int(datetime(YR+1,1,1,tzinfo=timezone.utc).timestamp())
    PIN={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}[YR]
    market=read_market(feed)
    verify(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    with np.load(ref,allow_pickle=False) as g:
        k=(g["t"]>=B)&(g["t"]<E)
        h,Y,p,b=(g[q][k] for q in ("t","y","prior","additive"))
    assert len(h)==(E-B)//H and all(h%H==0)
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]; wrong=(b>p)!=(Y==1); base=float(w[~wrong].sum())
    counts=Counter(); cases=Counter(); S=np.zeros(len(h),bool);T=S.copy()
    for i,t in enumerate(h):
        x=[market.get(t-j*H) for j in (2,1)]
        if any(u is None for u in x):counts["missing"]+=1;continue
        if any(not all(u) for u in x):counts["flat"]+=1;continue
        counts["support"]+=1;S[i]=1
        j,a=parse(x);cases[f"{a}:{j}"]+=1
        small=parse([[(m&3)|(4 if m&12 else 0) for m in u] for u in x],7)
        simple=parse(x[-1:])
        assert (small,simple)==((0,0),(0,0))
        counts["changed_after_second"]+=sum(x[0][j]!=x[1][j] for j in range(3))
        if a==3:
            assert j==2;T[i]=1
            counts["triple_error"]+=int(wrong[i]);counts[f"triple_error_class_{int(Y[i])}"]+=int(wrong[i]);counts["repair_capacity"]+=float(w[i]*wrong[i])
            q=sum(x[0][j]!=x[1][j] for j in range(3))
            counts[f"triple_changed_sources_{q}"]+=1
    m=np.unique(h.astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    add=np.searchsorted([.03,.08],np.abs(b-p),side='right')
    grp=m*3+add
    rng=np.random.default_rng(17);pp=np.zeros(999,int)
    for k in np.unique(grp[T]):
        hit=wrong[S&(grp==k)]
        pp+=rng.hypergeometric(int(hit.sum()),len(hit)-int(hit.sum()),int((T&(grp==k)).sum()),999)
    if YR==2021: assert (int(T.sum()),int(sum(T&wrong)))==(33,16)
    n=int(T.sum()); err=int(sum(T&wrong))
    print(json.dumps(dict(year=YR,n=len(h),support=int(S.sum()),cases=cases,errors=err,error_rate=err/n if n else None,
                          control_mean=float(pp.mean()/n) if n else None,control_ge=int(sum(pp>=err)),baseline=base,perfect=base+float(w[T&wrong].sum()),
                          err_class=np.bincount(Y[T&wrong].astype(int),minlength=2).tolist()),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
