import sys,json,hashlib,itertools
from pathlib import Path
import numpy as np
def ba(h,y):return float((h[y].mean()+h[~y].mean())/2)
def bounds(b,c,y,K):
    assert np.all(K|(b==c))
    u1=int(sum(~K&c));u0=int(sum(~K&~c))
    plus=int(sum(K&y));minus=int(sum(K&~y))
    tpc=int(sum(K&y&c));tnc=int(sum(K&~y&~c))
    tpdel=tpc-int(sum(K&y&b));tndel=tnc-int(sum(K&~y&~b))
    D=[];lo=[];hi=[]
    for m in range(u0+u1+1):
        p=plus+m;q=minus+u0+u1-m
        if not (p and q):continue
        D.append(.5*(tpdel/p+tndel/q))
        L=max(0,m-u0);U=min(m,u1)
        lo.append(.5*((tpc+L)/p+(tnc+u0-m+L)/q))
        hi.append(.5*((tpc+U)/p+(tnc+u0-m+U)/q))
    return np.array([min(D),max(D),min(lo),max(hi)]) if D else None
W=list(itertools.product((False,True),repeat=4));n=0
for b,c,y in itertools.product(W,repeat=3):
    b,c,y=map(np.asarray,(b,c,y));K=b!=c;z=[]
    for u in W:
        u=np.where(K,y,u)
        if not (u.any() and (~u).any()):continue
        a=ba(c==u,u)
        z.append([a-ba(b==u,u),a])
    if not z:continue
    D,A=np.asarray(z).T
    np.testing.assert_allclose(bounds(b,c,y,K),[D.min(),D.max(),A.min(),A.max()],atol=1e-12)
    n+=1
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(f);t=j['t'];y=j['y'].astype(bool);p=j['prior'];B=j['additive']>p;o=t-86400
assert len(o)==1826 and max(t)<1640995200 and np.all(o%86400==0) and np.all(np.diff(o)>0)
expect=dict(additive=.5452056249238236,only_volume=.5346139411514126,only_price=.5176705053525593,hours3=.5117393072505427)
replay={k:ba((j[k]>p)==y,y) for k in expect}
for k,x in replay.items():assert abs(x-expect[k])<1e-14
out=dict(fixture_cases=n,native_threshold_replay=replay,parts={})
for yr in ('2017-21',2020,2021):
    m=np.ones(len(y),bool) if yr=='2017-21' else o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    S,Y=B[m],y[m];scores={}
    for k in ('only_volume','only_price','hours3'):
        C=(j[k]>p)[m];base=ba(S==Y,Y);v=ba(C==Y,Y)
        agree0=np.flatnonzero((S==C)&~S);agree1=np.flatnonzero((S==C)&S);R={}
        for frac in (0,.25,.5):
            K=S!=C
            for z in (agree0,agree1):K[z[:int(len(z)*frac)]]=True
            lo,hi,L,U=bounds(S,C,Y,K)
            assert lo-1e-12<=v-base<=hi+1e-12 and L<=v+1e-12 and U+1e-12>=v
            R[str(frac)]=dict(n_verified=int(sum(K)),gap_pp=[100*lo,100*hi],absolute=[L,U])
        scores[k]=dict(actual=v,base=base,views=R)
    out['parts'][yr]=dict(n=int(sum(m)),scores=scores)
print(json.dumps(out,indent=2))
