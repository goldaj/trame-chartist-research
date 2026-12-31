"""Peer wick and body temporal crosslag across four assets; frozen causal D1 study."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
from fractions import Fraction
from itertools import product,combinations
HASHES=[
["bbbdafc4ed9c907508658897f0a8952d5a0ded98b2d6b5acd8b79ba49db981fe","ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef","edaff15361d551c68b0d8b2cea1c60aff6605579378dab01f6456ded3a3c1cee","ff873b907b8c4d0866bbef1d04482c42eb9f1b55ee03a40b7bb642bca59bbafd"],
["2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"],
["949b87768ec6823974f9eb16620488af3ecf25da7cf162ddf44db45ce0acb8b8","2dfe2c5fe5d91fce673348b5aba060e7c98749866103ab199003ca9c969cc6a2","a755baeda64476820f8197e69e46f7990bdda4008a48adbc825ac448305dbe56","ddb9fbfea386da265e129537ff7a6f9449321ac9e0a30dae44d2bde49569ffab"],
["e303e15323f565abdec36a3fed076f48fdb878e30498360d81b31a06f5d3f011","00f6e86a6daec6e3677dc9d2a682f9dbbf644615b71e16551bf431c4d6510c38","ce5bcd7e1f80b2dbc7567999f099527734331ea5995601e66899a89e43f28166","92c38c83d7b7cab7a5ef95d1efaa606298165d5192efdfc642e52782b570a951"]]
def read(roots):
    ts=[];vals=[];trim=[]
    for i,coin in enumerate(["BTC","ETH","XRP","LTC"]):
        days=[];v=[]
        for j,y in enumerate(range(2018,2022)):
            d=roots[2*i+(j>=2)] if i<2 else roots[i+2]
            raw=(Path(d)/f"{y}.json").read_bytes()
            assert hashlib.sha256(raw).hexdigest()==HASHES[i][j],(coin,y)
            a=json.loads(raw)["data"];assert a["pair"]==coin+"/USD"
            start=int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp());n=365+calendar.isleap(y);end=start+n*86400
            z=a["ohlc"];keep=[r for r in z if start<=int(r["timestamp"])<end];trim.append({"asset":coin,"year":y,"outside":len(z)-len(keep)})
            assert len(keep)==n
            for k,row in enumerate(keep):
                t=int(row["timestamp"]);assert t==start+k*86400
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open']),Fraction(row['volume'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])









def BA(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))



def bucket(a,b):
    if b==0:return 3
    return 0 if 3*a<b else 2 if 3*a>2*b else 1
def mass(q,p):
    z=[abs(int(v))**p for v in q]
    return (sum(w for v,w in zip(q,z) if v>0),sum(z))
def ratio(q,p):
    a,b=mass(q,p)
    return Fraction(abs(2*a-b),2*b) if b else Fraction(0)
def rank(w):
    out=[2+2*sum(v<z for v in w)+sum(v==z for v in w)-1 for z in w]
    assert sum(out)==12 and all(2<=v<=6 for v in out)
    return out
def token(s,w):return sum(u*v for u,v in zip(s,w))
def ret(r):
    a=abs(r)*10**6
    return (int(r>0)-int(r<0))*max(int(r!=0),(2*a.numerator+a.denominator)//(2*a.denominator))
def res_features(v,m,m_lag):
    r=[a-b for a,b in zip(v,m)];rl=[a-b for a,b in zip(v,m_lag)];rr=[a-b for a,b in zip(v,m[::-1])]
    assert all(a+b==c for a,b,c in zip(r,m,v))
    l=int(v[-1]>0);Q=lambda x:bucket(*mass(x,2));L=lambda x:bucket(*mass(x,1))
    half=lambda x:4*Q(x[:4])+Q(x[4:])
    u=Q(r);n=sum(x>0 for x in r)
    return [4*l+u,4*l+L(r),16*l+half(r),4*l+Q(m),12*l+3*u+n//3,16*l+4*u+Q(m),4*l+Q(rl),16*l+half(rl),4*l+Q(rr),16*l+half(rr)]
RES_NAMES=["RES-Q","RES-L","RES-HALF","FACTOR-Q","RES-COUNT","RES-FACTOR","RES-LAG7","RES-HALF-LAG7","RES-REV","RES-HALF-REV"]
def features(q,i,g):
    v=q[g,i-7:i+1]
    l=int(v[-1]>0);ps=[h for h in range(4) if h!=g]
    s=[int(q[h,i]>0) for h in ps]
    a=[ratio(q[h,i-7:i+1],2) for h in ps]
    b=[ratio(q[h,i-7:i+1],1) for h in ps]
    lag=[ratio(q[h,i-14:i-6],2) for h in ps]
    w=rank(a)
    med=lambda j:sorted(q[h,j] for h in ps)[1]
    m=[med(j) for j in range(i-7,i+1)];ml=[med(j) for j in range(i-14,i-6)]
    return [l,4*l+sum(s),4*l+bucket(*mass(v,2)),16*l+4*bucket(*mass(v[:4],2))+bucket(*mass(v[4:],2)),13*l+token(s,w),13*l+token(s,rank(b)),13*l+token(s,w[1:]+w[:1]),13*l+token(s,rank(lag))]+res_features(v,m,ml)
def date_pool(x,y,k):
    assert x.shape==y.shape and x.shape[0]==3
    rows=np.zeros((2,k),dtype=int);dates=np.zeros((2,k),dtype=int);weight=np.zeros((2,k),dtype=int)
    for i in range(x.shape[1]):
        xx=x[:,i];yy=y[:,i]
        for c in set(xx):
            v=yy[xx==c];n=len(v);assert 6%n==0
            c0=int((v==0).sum());c1=n-c0
            rows[:,c]+=[c0,c1];dates[:,c]+=[int(c0>0),int(c1>0)];weight[:,c]+=[6*c0//n,6*c1//n];assert 6*c0//n+6*c1//n==6
    assert np.all(dates<=rows)
    freq=weight.astype(float)/6+4/k;freq/=freq.sum(axis=1,keepdims=True)
    return (freq[1]>freq[0]).astype(int),np.min(dates,axis=0)>=5
def fixture():
    n=0
    for v in product(range(-2,3),repeat=4):
        for p in (1,2):
            a,b=mass(v,p);k=bucket(a,b)
            assert k==bucket(*mass([3*x for x in v],p))==bucket(*mass(v[::-1],p))
            assert bucket(*mass([-x for x in v],p))==(3 if k==3 else 2-k)
            assert ratio(v,p)==ratio([-x for x in v],p)==ratio([3*x for x in v],p)
            n+=1
    for v in product(range(2),repeat=6):
        x=np.array(v[:3])[:,None];y=np.array(v[3:])[:,None]
        assert all(np.array_equal(a,b) for a,b in zip(date_pool(x,y,2),date_pool(x[::-1],y[::-1],2)))
        assert all(0<=token(s,rank(v[:3]))<=12 for s in product(range(2),repeat=3))
        n+=1
    return n
def residual_fixture():
    n=0
    for v in product((-1,0,1),repeat=4):
        for m in product((-1,0,1),repeat=4):
            r=[a-b for a,b in zip(v,m)]
            assert all(a+b==c for a,b,c in zip(r,m,v))
            assert r==[a+9-(b+9) for a,b in zip(v,m)]
            assert [-x for x in r]==[-a+b for a,b in zip(v,m)]
            assert bucket(*mass(r,2))==bucket(*mass(r[::-1],2))
            assert all(a==0 for a in [x-x for x in v])
            assert bucket(*mass(v,2))==bucket(*mass([x-0 for x in v],2))
            assert sorted(m)==sorted(m[::-1])
            n+=1
    return n
NAMES=["LAST","COUNT","RES-Q","OWN","PEER","DIFF","JOINT","DIFF-LAG1","DIFF-LAG7","GAP7","PEER-BODY"]
NAMES += ["XSEC","XSEC-ROT","XSEC-LAG7","XSEC-ADJ","XSEC-ADJ-ROT","OWN-CHANGE"]
NAMES += ["SWING","SWING-ROT","ENTER","ENTER-ROT","EXIT","EXIT-ROT"]
NAMES += ["SHOCK-DOT","SHOCK-DOT-ROT","SHOCK-HALF","SHOCK-HALF-ROT","SHOCK-ENERGY","SHOCK-ENERGY-ROT"]
NAMES += ["LOC-EXCESS","LOC-EXCESS-ROT","LOC-WIDE","LOC-WIDE-ROT","LOC-RANGE","LOC-RANGE-ROT"]
NAMES += ["LOC-DRIFT","LOC-DRIFT-ROT","LOC-DRIFT-ALIGN","LOC-DRIFT-ALIGN-ROT","LOC-DRIFT-HALF","LOC-DRIFT-HALF-ROT"]
NAMES += ["PEER-GAP-OWN-BODY","PEER-GAP-OWN-BODY-ROT","OWN-GAP-PEER-BODY","OWN-GAP-PEER-BODY-ROT","CROSS-GAP-ASYM","CROSS-GAP-ASYM-ROT"]
NAMES += ["BODY-SHARE-DRIFT","BODY-SHARE-DRIFT-ROT","BODY-SHARE-ALIGN","BODY-SHARE-ALIGN-ROT","BODY-SHARE-HALF","BODY-SHARE-HALF-ROT"]
NAMES += ["PEER-TAIL-OWN-BODY","PEER-TAIL-OWN-BODY-ROT","OWN-TAIL-PEER-BODY","OWN-TAIL-PEER-BODY-ROT","PEER-TAIL-BODY-NET","PEER-TAIL-BODY-NET-ROT"]

NAMES += ["OWN-CLOSE-PEER-RANGE","OWN-CLOSE-PEER-RANGE-ROT","PEER-CLOSE-OWN-RANGE","PEER-CLOSE-OWN-RANGE-ROT","DISJOINT-RANGE","DISJOINT-RANGE-ROT"]
NAMES += ["EXCURSION-DIRECTION","EXCURSION-DIRECTION-ROT","EXCURSION-ONE-SIDE","EXCURSION-ONE-SIDE-ROT","EXCURSION-EXPAND","EXCURSION-EXPAND-ROT"]
NAMES += ["PEER-MEAN-CONFLICT","PEER-MEAN-CONFLICT-ROT","PEER-SKEW-ALIGN","PEER-SKEW-ALIGN-ROT","PEER-OUTSIDE","PEER-OUTSIDE-ROT"]
SIZES=[2,8,8]+[10]*14+[10]*60
# Names from parent deliberately retained internally for result compatibility;
# semantic display names changed below according to the new protocol.
DISPLAY={"OWN":"VOL-OWN","PEER":"VOL-PEER","DIFF":"HALF-PEER","JOINT":"HALF-OWN","DIFF-LAG1":"HALF-PEER-ROT","DIFF-LAG7":"HALF-PEER-LAG7","GAP7":"HALF-RES-PEER","PEER-BODY":"CROSS-PEER"}
def share(t):
    assert all(x>=0 for x in t)
    z=sum(t)
    return [x/z for x in t] if z else [Fraction(1,4)]*4
def sg(x):return int(x>0)-int(x<0)
def rank8(w):
    return [sum(z<x for z in w) for x in w]
def tau(a,b):
    return sum(sg(a[j]-a[i])*sg(b[j]-b[i]) for i,j in combinations(range(len(a)),2))
def bin5(s):return 0 if s<=-10 else 1 if s<0 else 2 if s==0 else 3 if s<10 else 4
def ranks(d,g,i):
    return rank8(list(d[g,i-7:i+1,4]))
def crossrank(x):return [sum(y<v for y in x) for v in x]
def adj(x,y):return sum(sg(x[j]-x[j-1])*sg(y[j]-y[j-1]) for j in range(1,len(x)))
def swing(a,b):
    # Crossing top half: with ties rank exactly 2 or above.
    a=[int(x>=2) for x in a];b=[int(y>=2) for y in b]
    da=[a[j]-a[j-1] for j in range(1,len(a))]
    db=[b[j]-b[j-1] for j in range(1,len(b))]
    return (sum(x*y for x,y in zip(da,db)),sum(int(x==1)*y for x,y in zip(da,db)),sum(int(x==-1)*y for x,y in zip(da,db)))
def shocks(a,b):
    # Signed bounded normalized relative volume change, zero denominator handled upstream.
    p=[x*y for x,y in zip(a,b)]
    return [sum(p),sum(p[4:])-sum(p[:4]),sum((x-y)**2 for x,y in zip(a,b))]
def shockbin(j,x):
    if j==2:return 0 if x<=Fraction(1,8) else 1 if x<=Fraction(1,2) else 2 if x<=1 else 3 if x<=2 else 4
    return 0 if x<=Fraction(-1,2) else 1 if x<0 else 2 if x==0 else 3 if x<Fraction(1,2) else 4
def shock_fixture():
    n=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        a=[Fraction(x,2) for x in v];b=a[:]
        r=shocks(a,b);z=shocks(a,b[1:]+b[:1]);rev=shocks(a[::-1],b[::-1])
        assert r[2]==0 and r[0]>=0 and rev==[r[0],-r[1],r[2]]
        assert shocks(a,b)==shocks(b,a) and shocks([-x for x in a],[-x for x in b])==r
        for j in range(3):diff[j]+=shockbin(j,r[j])!=shockbin(j,z[j])
        n+=1
    return n,diff

def locstats(ownloc,ownrange,peerloc,peerrange):
    a=[sg(x-y) for x,y in zip(ownloc,peerloc)]
    b=[sg(x-y) for x,y in zip(ownrange,peerrange)]
    return [sum(a),sum(x for x,y in zip(a,b) if y>0),sum(x*y for x,y in zip(a,b))]
def loc_fixture():
    n=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        a=list(v[:4]);b=list(v[4:]);zero=[0]*4
        orig=locstats(a,b,zero,zero)
        assert orig==locstats([x+3 for x in a],[x+5 for x in b],[3]*4,[5]*4)
        assert orig==locstats(a[::-1],b[::-1],zero,zero)
        assert locstats([-x for x in a],b,zero,zero)==[-x for x in orig]
        real=locstats(a*2,b*2,b*2,a*2);rot=locstats(a*2,b*2,(b*2)[1:]+[b[0]],(a*2)[1:]+[a[0]])
        for j in range(3):diff[j]+=real[j]!=rot[j]
        n+=1
    return n,diff

def drift(a,b):
    v=[sg(x-y) for x,y in zip(a,b)]
    return [sum(v),sum(sg(x)*sg(y) for x,y in zip(a,b)),sum(v[4:])-sum(v[:4])]
def drift_fixture():
    n=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        a=list(v[:4])*2;b=list(v[4:])*2
        # Second half of one word reordered, preserving its marginal.
        a[4:]=a[4:][::-1]
        r=drift(a,b);z=drift(a,b[1:]+b[:1])
        assert drift(b,a)==[-r[0],r[1],-r[2]]
        assert drift(a[::-1],b[::-1])==[r[0],r[1],-r[2]]
        assert drift([-x for x in a],[-x for x in b])==[-r[0],r[1],-r[2]]
        assert drift([3*x for x in a],[3*x for x in b])==r
        for j in range(3):diff[j]+=r[j]!=z[j]
        n+=1
    return n,diff


def cross_gap_body(a,b,p,q):
    # A and B are own normalized gap/body; P and Q are contemporaneous peer medians.
    # Lead direction here means ordinals within the same completed candle, not an actual intraday timestamp.
    f=sum(sg(x)*sg(y) for x,y in zip(p,b))
    r=sum(sg(x)*sg(y) for x,y in zip(a,q))
    return [f,r,f-r]
def cross_gap_fixture():
    n=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        a=list(v[:2])*4;b=list(v[2:4])*4;p=list(v[4:6])*4;q=list(v[6:])*4
        # Mix ordering in the second half, with common shift for both peer words.
        p[4:]=p[4:][::-1];q[4:]=q[4:][::-1]
        r=cross_gap_body(a,b,p,q);z=cross_gap_body(a,b,p[1:]+p[:1],q[1:]+q[:1])
        assert r[2]==r[0]-r[1]
        assert cross_gap_body(p,q,a,b)==[r[1],r[0],-r[2]]
        assert cross_gap_body(a[::-1],b[::-1],p[::-1],q[::-1])==r
        assert cross_gap_body([-x for x in a],[-x for x in b],[-x for x in p],[-x for x in q])==r
        for j in range(3):diff[j]+=r[j]!=z[j]
        n+=1
    return n,diff


def body_share(body,width):
    assert width>=abs(body)
    return abs(body)/width if width else Fraction(0)
def body_share_fixture():
    n=0
    for w in range(5):
        for b in range(-w,w+1):
            v=body_share(Fraction(b),Fraction(w))
            assert 0<=v<=1 and v==body_share(Fraction(-b),Fraction(w))==body_share(Fraction(3*b),Fraction(3*w))
            n+=1
    # Distinct signed changes across eight observations, joint time rotation of peer word.
    k=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        a=list(v[:4])*2;b=list(v[4:])*2
        a[4:]=a[4:][::-1]
        r=drift(a,b);z=drift(a,b[1:]+b[:1])
        assert drift(b,a)==[-r[0],r[1],-r[2]]
        for j in range(3):diff[j]+=r[j]!=z[j]
        k+=1
    return n,k,diff

def wick_vote(c,h,l,o):
    assert l<=min(c,o)<=max(c,o)<=h
    return sg((h-max(c,o))-(min(c,o)-l))
def cross_tail(a,b,p,q):
    f=sum(p[j-1]*b[j] for j in range(1,len(a)))
    r=sum(a[j-1]*q[j] for j in range(1,len(a)))
    return [f,r,f-r]
def cross_tail_fixture():
    n=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        a=list(v[:2])*4;b=list(v[2:4])*4;p=list(v[4:6])*4;q=list(v[6:])*4
        p[4:]=p[4:][::-1];q[4:]=q[4:][::-1]
        r=cross_tail(a,b,p,q);z=cross_tail(a,b,p[1:]+p[:1],q[1:]+q[:1])
        assert r[2]==r[0]-r[1]
        assert cross_tail(p,q,a,b)==[r[1],r[0],-r[2]]
        assert cross_tail([-x for x in a],[-x for x in b],[-x for x in p],[-x for x in q])==r
        for j in range(3):diff[j]+=r[j]!=z[j]
        n+=1
    geom=0
    for o,c,h,l in product(range(-2,3),repeat=4):
        if not l<=min(c,o)<=max(c,o)<=h:continue
        v=wick_vote(c,h,l,o)
        assert wick_vote(3*c+7,3*h+7,3*l+7,3*o+7)==v and wick_vote(-c,-l,-h,-o)==-v
        geom+=1
    return n,diff,geom


def rel_interval(c,loc,width):
    lo=c-loc*width;hi=lo+width
    assert lo<=c<=hi
    return (lo,c,hi)
def outside(x,l,h):return int(x>h)-int(x<l)
def envelope_comparison(a,b):
    f=sum(outside(x[1],y[0],y[2]) for x,y in zip(a,b))
    r=sum(outside(y[1],x[0],x[2]) for x,y in zip(a,b))
    d=sum(int(x[0]>y[2])-int(x[2]<y[0]) for x,y in zip(a,b))
    return [f,r,d]
def envelope_fixture():
    n=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        a=[(x-(j%2),x,x+((j+1)%2)) for j,x in enumerate(list(v[:4])*2)]
        b=[(x-((j+1)%2),x,x+(j%2)) for j,x in enumerate(list(v[4:])*2)]
        r=envelope_comparison(a,b);z=envelope_comparison(a,b[1:]+b[:1])
        assert envelope_comparison(b,a)==[r[1],r[0],-r[2]]
        assert envelope_comparison(a[::-1],b[::-1])==r
        assert envelope_comparison([(-h,-c,-l) for l,c,h in a],[(-h,-c,-l) for l,c,h in b])==[-x for x in r]
        assert envelope_comparison([tuple(3*x+2 for x in s) for s in a],[tuple(3*x+2 for x in s) for s in b])==r
        assert envelope_comparison(a,a)==[0,0,0]
        for j in range(3):diff[j]+=r[j]!=z[j]
        n+=1
    return n,diff

def open_excursions(interval,gap):
    l,c,h=interval
    assert l<=gap<=h
    return (h-gap,gap-l)
def excursion_dominance(a,b):
    v=[(sg(x[0]-y[0]),sg(x[1]-y[1])) for x,y in zip(a,b)]
    return [sum(x-y for x,y in v),sum(x if x*y<0 else 0 for x,y in v),sum(x if x==y else 0 for x,y in v)]
def excursion_fixture():
    n=0;diff=[0,0,0]
    for v in product((0,1,2),repeat=8):
        a=list(zip(v[:4],v[4:]));a=a+a[::-1];b=list(zip(v[4:],v[:4]));b=b[1:]+b[:1]+b[::-1]
        r=excursion_dominance(a,b);z=excursion_dominance(a,b[1:]+b[:1])
        assert excursion_dominance(b,a)==[-x for x in r]
        assert excursion_dominance([(l,u) for u,l in a],[(l,u) for u,l in b])==[-r[0],-r[1],r[2]]
        assert excursion_dominance(a[::-1],b[::-1])==r
        assert excursion_dominance(a,a)==[0,0,0]
        for j in range(3):diff[j]+=r[j]!=z[j]
        n+=1
    assert open_excursions((-2,0,3),0)==(3,2)
    return n,diff

def peer_disagreement(own,peers):
    # Three individual peers: preserve the asymmetric spread hidden by median reduction.
    a=b=c=0
    for x,p in zip(own,peers):
        assert len(p)==3
        lo,mid,hi=sorted(p);total=sum(p)
        a+=sg(total) if sg(total)!=sg(mid) else 0
        b+=sg(x)*sg(total-3*mid)
        c+=1 if x>hi else -1 if x<lo else 0
    return [a,b,c]
def disagreement_fixture():
    n=0;diff=[0,0,0]
    for v in product((-1,0,1),repeat=8):
        own=list(v);peers=[(v[(i+2)%8],2*v[(i+3)%8],3*v[(i+5)%8]) for i in range(8)]
        r=peer_disagreement(own,peers);z=peer_disagreement(own,peers[1:]+peers[:1])
        assert r==peer_disagreement([3*x for x in own],[tuple(3*x for x in p) for p in peers])
        assert r==peer_disagreement(own,[p[::-1] for p in peers])
        assert r==peer_disagreement(own[::-1],peers[::-1])
        assert peer_disagreement([-x for x in own],[tuple(-x for x in p) for p in peers])==[-r[0],r[1],-r[2]]
        for j in range(3):diff[j]+=r[j]!=z[j]
        n+=1
    assert peer_disagreement([0]*8,[(-3,1,1)]*8)==[-8,0,0]
    return n,diff
def scores(q,t,s,h,z,zz,i,g):
    v=list(q[g,i-7:i+1]);l=int(v[-1]>0);ps=[j for j in range(4) if j!=g]
    med=lambda a,k:sorted(a[j,k] for j in ps)[1]
    m=[med(q,k) for k in range(i-7,i+1)];r=[a-b for a,b in zip(v,m)]
    a=list(z[g,i]);b=[sorted(z[j,i,k] for j in ps)[1] for k in range(8)]
    b7=[sorted(z[j,i-7,k] for j in ps)[1] for k in range(8)]
    c=lambda x:5*l+bin5(x)
    small=lambda x:0 if x<=-4 else 1 if x<0 else 2 if x==0 else 3 if x<4 else 4
    dif=lambda x,y:tau(x[4:],y[4:])-tau(x[:4],y[:4])
    f=lambda x,y:5*l+small(dif(x,y))
    x=list(zz[g,i-7:i+1,0]);y=list(zz[g,i-7:i+1,1]);yrot=y[1:]+y[:1];ylag=list(zz[g,i-14:i-6,1]);own=list(zz[g,i-7:i+1,2])
    local=lambda t:5*l+(0 if t<=-3 else 1 if t<0 else 2 if t==0 else 3 if t<3 else 4)
    ownshock=[(v-1)/(v+1) for v in zz[g,i-7:i+1,2]]
    peershock=[sorted((zz[j,k,2]-1)/(zz[j,k,2]+1) for j in ps)[1] for k in range(i-7,i+1)]
    sr=shocks(ownshock,peershock);st=shocks(ownshock,peershock[1:]+peershock[:1])
    extra=[5*l+shockbin(j,v) for j in range(3) for v in (sr[j],st[j])]
    ol=list(zz[g,i-7:i+1,3]);orr=list(zz[g,i-7:i+1,4]);pl=[med(zz[:,:,3],j) for j in range(i-7,i+1)];pr=[med(zz[:,:,4],j) for j in range(i-7,i+1)]
    real=locstats(ol,orr,pl,pr);rot=locstats(ol,orr,pl[1:]+pl[:1],pr[1:]+pr[:1]);new=[local(x) for j in range(3) for x in (real[j],rot[j])]
    ownlocdrift=[zz[g,k,3]-zz[g,k-1,3] for k in range(i-7,i+1)]
    peerlocdrift=[sorted(zz[j,k,3]-zz[j,k-1,3] for j in ps)[1] for k in range(i-7,i+1)]
    dr=drift(ownlocdrift,peerlocdrift);dt=drift(ownlocdrift,peerlocdrift[1:]+peerlocdrift[:1]);drnew=[local(x) for j in range(3) for x in (dr[j],dt[j])]
    ga=list(zz[g,i-7:i+1,5]);bo=list(zz[g,i-7:i+1,6]);pg=[med(zz[:,:,5],k) for k in range(i-7,i+1)];pb=[med(zz[:,:,6],k) for k in range(i-7,i+1)]
    cw=cross_gap_body(ga,bo,pg,pb);cr=cross_gap_body(ga,bo,pg[1:]+pg[:1],pb[1:]+pb[:1]);cg=[local(x) for j in range(3) for x in (cw[j],cr[j])]
    ownBodyShare=[zz[g,k,7]-zz[g,k-1,7] for k in range(i-7,i+1)]
    peerBodyShare=[sorted(zz[j,k,7]-zz[j,k-1,7] for j in ps)[1] for k in range(i-7,i+1)]
    sd=drift(ownBodyShare,peerBodyShare);st=drift(ownBodyShare,peerBodyShare[1:]+peerBodyShare[:1]);bsnew=[local(x) for j in range(3) for x in (sd[j],st[j])]
    at=list(zz[g,i-7:i+1,8]);bt=[sg(x) for x in bo];pt=[med(zz[:,:,8],k) for k in range(i-7,i+1)];qt=[sorted(sg(zz[j,k,6]) for j in ps)[1] for k in range(i-7,i+1)]
    ct=cross_tail(at,bt,pt,qt);rt=cross_tail(at,bt,pt[1:]+pt[:1],qt[1:]+qt[:1]);tcnew=[local(x) for j in range(3) for x in (ct[j],rt[j])]
    ea=[rel_interval(zz[g,k,5]+zz[g,k,6],zz[g,k,3],zz[g,k,4]) for k in range(i-7,i+1)]
    eb=[]
    for k in range(i-7,i+1):
        vv=[rel_interval(zz[j,k,5]+zz[j,k,6],zz[j,k,3],zz[j,k,4]) for j in ps]
        eb.append(tuple(sorted(v[z] for v in vv)[1] for z in range(3)))
    er=envelope_comparison(ea,eb);et=envelope_comparison(ea,eb[1:]+eb[:1]);enew=[local(x) for j in range(3) for x in (er[j],et[j])]
    exa=[open_excursions(v,zz[g,k,5]) for v,k in zip(ea,range(i-7,i+1))]
    exb=[]
    for k in range(i-7,i+1):
        vv=[open_excursions(rel_interval(zz[j,k,5]+zz[j,k,6],zz[j,k,3],zz[j,k,4]),zz[j,k,5]) for j in ps]
        exb.append(tuple(sorted(v[z] for v in vv)[1] for z in range(2)))
    xr=excursion_dominance(exa,exb);xt=excursion_dominance(exa,exb[1:]+exb[:1]);xnew=[local(x) for j in range(3) for x in (xr[j],xt[j])]
    triplets=[tuple(q[j,k] for j in ps) for k in range(i-7,i+1)];d1=peer_disagreement(v,triplets);d2=peer_disagreement(v,triplets[1:]+triplets[:1]);pd=[local(x) for j in range(3) for x in (d1[j],d2[j])]
    return [l,4*l+sum(q[k,i]>0 for k in ps),4*l+bucket(*mass(r,2)),c(tau(v,a)),c(tau(v,b)),f(v,b),f(v,a),f(v,b[1:]+b[:1]),f(v,b7),f(r,b),c(tau(v,b)-tau(v[:4],b[:4])-tau(v[4:],b[4:])),c(tau(x,y)),c(tau(x,yrot)),c(tau(x,ylag)),local(adj(x,y)),local(adj(x,yrot)),c(tau(v,own)),*(local(z) for z in [swing(x,y)[0],swing(x,yrot)[0],swing(x,y)[1],swing(x,yrot)[1],swing(x,y)[2],swing(x,yrot)[2]]),*extra,*new,*drnew,*cg,*bsnew,*tcnew,*enew,*xnew,*pd]
def turn_fixtures():
    n=0
    for v in product((-1,0,1),repeat=8):
        a=rank8(v);b=a[1:]+a[:1];x=tau(v,a)
        assert x>=0 and x==tau([3*y+4 for y in v],a)==tau(v[::-1],a[::-1])
        assert x==-tau(v,[-y for y in a])
        assert min(a)>=0 and max(a)<=7
        assert 0<=bin5(tau(v,b))<=4
        de=tau(v[4:],a[4:])-tau(v[:4],a[:4]);rv=v[::-1];ra=a[::-1]
        assert de==-(tau(rv[4:],ra[4:])-tau(rv[:4],ra[:4]))
        assert crossrank(v[:4])==crossrank([3*y+4 for y in v[:4]])
        assert adj(v,a)>=0 and adj(v,a)==adj(v[::-1],a[::-1])
        assert adj(v,[-y for y in a])==-adj(v,a)
        z=swing(a,b);u=swing(a[::-1],b[::-1]);assert z[0]==z[1]-z[2] and z[0]==u[0] and z[1]==-u[2] and z[2]==-u[1]
        n+=1
    return n
def run(roots):
    ts,d,trim=read(roots);assert all(x>0 for x in d[:,:,4].flat),'positive volume required';stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    q=np.zeros(d.shape[:2],dtype=object)
    t=np.zeros((4,len(ts),2),dtype=object)
    for g in range(4):
        for i in range(len(ts)):
            t[g,i]=[d[g,i,0]*d[g,i,4],d[g,i,4]]
            if i:
                q[g,i]=ret(d[g,i,0]/d[g,i-1,0]-1)
                assert (q[g,i]>0)==(d[g,i,0]>d[g,i-1,0])
    s=np.array([share(list(t[:,i,0])) for i in range(len(ts))],dtype=object).T
    h=np.array([sum(v*v for v in s[:,i]) for i in range(len(ts))],dtype=object)
    z=np.zeros((*d.shape[:2],8),dtype=int);zz=np.zeros((*d.shape[:2],9),dtype=object)
    for i in range(1,len(ts)):
        vol=[d[g,i,4]/d[g,i-1,4] if d[g,i-1,4]>0 else Fraction(0) for g in range(4)]
        x=crossrank(q[:,i]);y=crossrank(vol)
        for g in range(4):
            width=d[g,i,1]-d[g,i,2];loc=(d[g,i,0]-d[g,i,2])/width if width else Fraction(1,2)
            rr=width/d[g,i-1,0];assert 0<=loc<=1 and rr>=0
            gap=(d[g,i,3]-d[g,i-1,0])/d[g,i-1,0];body=(d[g,i,0]-d[g,i,3])/d[g,i-1,0]
            assert gap+body==d[g,i,0]/d[g,i-1,0]-1
            zz[g,i]=[x[g],y[g],vol[g],loc,rr,gap,body,body_share(body,rr),wick_vote(*d[g,i,:4])]
    for g in range(4):
        for i in range(7,len(ts)):
            z[g,i]=ranks(d,g,i)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7)
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    X=np.array([[scores(q,t,s,h,z,zz,i,g) for i in ix] for g in range(4)])
    assert np.all((X>=0)&(X<np.array(SIZES))) and tr.sum()==148
    pre=0
    for g in range(4):
        for j,i in enumerate(ix[::31]):
            assert list(X[g,j*31])==scores(q[:,:i+1],t[:,:i+1],s[:,:i+1],h[:i+1],z[:,:i+1],zz[:,:i+1],i,g);pre+=1
    def learn(x,y,k):
        f=np.stack([np.bincount(x[y==b],minlength=k) for b in (0,1)])
        freq=f+4/k;freq=freq/freq.sum(axis=1,keepdims=True)
        return (freq[1]>freq[0]).astype(int),np.min(f,axis=0)>=5
    output=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        y=Y[g];x=X[g];base=learn(x[tr,0],y[tr],2)[0][x[:,0]]
        P={"LAST":base,"COUNT":learn(x[tr,1],y[tr],8)[0][x[:,1]]};supports={}
        for j,name in enumerate(NAMES[2:],2):
            k=SIZES[j];v,sp=learn(x[tr,j],y[tr],k);z=x[:,j]
            P[name]=np.where(sp[z],v[z],base);supports[name]=sp
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];n=len(y2)
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            def bd(v):
                w=v[bi];bt=.5*((w*(qy==0)).sum(axis=1)/n0+(w*(qy==1)).sum(axis=1)/n1);return float(np.sort(bt)[50])
            def cmp(v,b):
                diff=v-b;return dict(delta=float(BA(diff,y2)),lower=bd(diff),R=int((diff==1).sum()),D=int((diff==-1).sum()),byClass=[dict(R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)])
            Q={k:(v[te]==y2).astype(int) for k,v in P.items()};results=[]
            for k,name in enumerate(NAMES):
                m=Q[name];r=dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m))
                if name in supports:
                    cells=x[te,k];ns=supports[name]
                    c0=np.bincount(cells[y2==0],minlength=SIZES[k]);c1=np.bincount(cells[y2==1],minlength=SIZES[k])
                    best=np.maximum(c0/(2*int((y2==0).sum())),c1/(2*int((y2==1).sum())))
                    miss=~ns[cells];fallback=((base[te]==y2)&miss)
                    ceiling=float(best[ns].sum()+.5*(fallback[y2==0].mean()+fallback[y2==1].mean()))
                    assert ceiling+1e-12>=r["ba"]
                    r.update(vsLAST=cmp(m,Q["LAST"]),vsCOUNT=cmp(m,Q["COUNT"]),support=int(ns[cells].sum()),oracle=float(best.sum()),oracleSupported=ceiling,vsResQ=cmp(m,Q["RES-Q"]),vsOWN=cmp(m,Q["OWN"]),vsPEER=cmp(m,Q["PEER"]),vsDIFF=cmp(m,Q["DIFF"]),vsLag=cmp(m,Q["DIFF-LAG7"]),distinctFromDiff=int((cells!=x[te,5]).sum()),ownPeerDiff=int((x[te,3]!=x[te,4]).sum()))
                if k>=17:r['vsMatchedRotation']=cmp(m,Q[NAMES[k+1 if k%2==1 else k-1]])
                r['name']=DISPLAY.get(name,name);results.append(r)
            output.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=results))
    return dict(disagreementFixture=disagreement_fixture(),excursionFixture=excursion_fixture(),envelopeFixture=envelope_fixture(),crossTailFixture=cross_tail_fixture(),train=int(tr.sum()),fixtures=turn_fixtures(),shockFixture=shock_fixture(),locFixture=loc_fixture(),driftFixture=drift_fixture(),crossGapFixture=cross_gap_fixture(),bodyShareFixture=body_share_fixture(),prefix=pre,hashes=HASHES,trim=trim,windows=output,npVersion=np.__version__,python=sys.version.split()[0])
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

