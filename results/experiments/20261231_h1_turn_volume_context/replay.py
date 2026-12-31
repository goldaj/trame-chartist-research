"""H1: temporal tail/body crosslag, on completed hourly bars."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
HASHES={
"2018-01":"007da2f49530adc43801bb53ea8965a80b2ec1e8cd6bd140a719bc86e8233d31",
"2018-02":"ebbca787208c4243d878d4e07c41ac4556ea3e5f58fa42bfc12672482a2e27be",
"2018-03":"74b794d2f2221925d3f62094b67de75989acd02a9094a027d7e69e253e35de0d",
"2018-04":"4922175b5b1702a71f4a15753ffe638d163f737c5878f7a9d2fe8923112d28d4",
"2018-05":"f8cd754629a336a713d871d752b9cd574d7871d8991c61d2ae4d73a7c205b5b9",
"2018-06":"cbbfcf080e1476ee9d88694774363b3b4ef428dec42e31102ca64ea3c5b4c31a",
"2018-07":"04a693658b7e06e172afebf06f31444c853688a0dd93193a05913c52f40d50fe",
"2018-08":"44512d29913715dbe653215516c27f162e7417f81450d0a96f3a47eeb6ff091b",
"2018-09":"262158769c85b18d66631cd40c3226fcedb4cdf5e1033b967f79f3d542d4da77",
"2018-10":"afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025",
"2018-11":"26956a649a77f091cf508f07c6c2640f3c640b78bf9730ae4aabef67a2d941da",
"2018-12":"a0cf4660c1a27fb54e7418bc72b32dcf226f91fee1b20d4af1e128a01bddfc15",
"2019-08":"221616f07d96e6a377e2e45422ede816bef930b075652a043e9f7523b99fb121",
"2019-09":"5d8dd5bac7ca82534f7de3f4303922843397bb3f8db2d7882eaed4d381f6cd2d",
"2019-11":"5fe3f9dbb257dd5e33e3a9a0f1f8c162dea3fd08bb4dad882d5bfb78e53997fd",
"2019-12":"ff3a4e886c00c7b72d98a1ff74a7656996a416a27ceb50e6e33fc882a3e84d79"}
def read(roots):
    rows={}
    for m,h in HASHES.items():
        y,mo=map(int,m.split("-"));root=roots[3 if y==2019 else 0 if mo<=6 else 1 if mo<=9 else 2]
        raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,m
        data=json.loads(raw)["data"];assert data["pair"]=="BTC/USD"
        a=data["ohlc"];start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(a)==n
        for i,z in enumerate(a):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            from decimal import Decimal
            vals=[Decimal(str(z[k]))*100_000_000 for k in ("open","high","low","close")]
            assert all(v==v.to_integral_value() for v in vals)
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]),Decimal(str(z['volume'])))
    return rows




















NAMES=["LAST","COUNT8","SIGNED","ABS","RANGE","CHANGE","ROT","ABS-ROT","LAG1","LAG7","L1","L1-ROT","L2","L2-ROT","RANGE-L1","RANGE-L1-ROT","RANGE-L2","RANGE-L2-ROT","HIST-AGE","HIST-AGE-ROT","HIST-ENTER","HIST-ENTER-ROT","HIST-EXIT","HIST-EXIT-ROT","PHASE-RANK","PHASE-RANK-SHIFT","PHASE-ALIGN","PHASE-ALIGN-SHIFT","PHASE-SURPRISE","PHASE-SURPRISE-SHIFT","PROXY-MEAN","PROXY-MEAN-ROT","PROXY-MEDIAN","PROXY-MEDIAN-ROT","PROXY-TILT","PROXY-TILT-ROT","EQUAL-MEAN","EQUAL-MEDIAN","PRIOR-SHIFT","PRIOR-SHIFT-ROT","PRIOR-CLOSEOUT","PRIOR-CLOSEOUT-ROT","PRIOR-REJECT","PRIOR-REJECT-ROT","GAP-SIGN","GAP-SIGN-ROT","BODY-SIGN","BODY-SIGN-ROT","GAP-BODY-CONFLICT","GAP-BODY-CONFLICT-ROT","POL-VOLUME","POL-VOLUME-ROT","POL-AMPLITUDE","POL-AMPLITUDE-ROT","POL-DIFFERENCE","POL-DIFFERENCE-ROT","TAIL-LEADS-BODY","TAIL-LEADS-BODY-ROT","BODY-LEADS-TAIL","BODY-LEADS-TAIL-ROT","TAIL-BODY-NET","TAIL-BODY-NET-ROT","PRIOR-QCROSS","LAG2-QCROSS","PRIOR-BCROSS","LAG2-BCROSS","PRIOR-CROSSDIFF","LAG2-CROSSDIFF"]
NAMES += ["SIGNED-RANGE-IOU","LAG2-RANGE-IOU","SIGNED-BODY-IOU","LAG2-BODY-IOU","SIGNED-IOU-DIFF","LAG2-IOU-DIFF"]
NAMES += ["DEPTH-RANGE","LAG-DEPTH-RANGE","DEPTH-BODY","LAG-DEPTH-BODY","DEPTH-TAIL-ONLY","LAG-DEPTH-TAIL-ONLY"]
NAMES += ["TURN-VOL-CONT","TURN-VOL-CONT-ROT","TURN-VOL-REV","TURN-VOL-REV-ROT","TURN-VOL-GAP","TURN-VOL-GAP-ROT"]
KEYS=[2,18]+[8]*16+[10]*6+[12,12,10,10,10,10]+[10]*56
def ba(ok,y):return float(.5*(ok[y==0].mean()+ok[y==1].mean()))
def sg(x):return int(x>0)-int(x<0)
def ret(rs,j):
    d=rs[j][0]-rs[j-1][0];a=abs(d)*10**6;b=rs[j-1][0]
    return sg(d)*max(int(d!=0),(2*a+b)//(2*b))
def tau(x,y):
    assert len(x)==len(y)
    n=len(x);return sum(sg(x[j]-x[i])*sg(y[j]-y[i]) for i in range(n) for j in range(i+1,n))
def bin4(z):return 0 if z<=-8 else 1 if z<0 else 2 if z<8 else 3
def ranks(x):
    return [2*sum(v<z for v in x)+sum(v==z for v in x)-1 for z in x]
def disp(x,y,p):
    return sum(abs(a-b)**p for a,b in zip(ranks(x),ranks(y)))
def dbin(z,p,n=8):
    M=sum(abs(2*(2*j-n+1))**p for j in range(n))
    return min(3,4*z//M)
def top(a,x):
    return int(2*sum(v<x for v in a)>=len(a))
def ages(a):
    d=[8,8,8]
    for j in range(1,len(a)):
        v=a[j]-a[j-1]
        if v:
            d[0]=len(a)-1-j;d[1 if v>0 else 2]=d[0]
    return d
def agediff(a,b):
    return [x-y for x,y in zip(ages(a),ages(b))]
def agebin(x):
    return 0 if x<=-3 else 1 if x<0 else 2 if x==0 else 3 if x<3 else 4
def phase_rank(x,previous):
    assert len(previous)==5
    return sum(a<x for a in previous)
def phase_summary(r,rv,rr):
    # Agreement of direction with upper phase-volume ranks, and rank gap in magnitude.
    return [rv[-1],sum(sg(x)*(2*y-5) for x,y in zip(r,rv)),sum(a-b for a,b in zip(rr,rv))]
def phasebin(j,x):
    if j==0:return x
    if j==1:return 0 if x<=-10 else 1 if x<0 else 2 if x==0 else 3 if x<10 else 4
    return 0 if x<=-8 else 1 if x<0 else 2 if x==0 else 3 if x<8 else 4

from fractions import Fraction
def proxy(x,w):
    assert len(x)==len(w) and len(x)>0 and all(v>=0 for v in w)
    w=[Fraction(v) for v in w]
    if sum(w)==0:w=[Fraction(1)]*len(x)
    tot=sum(w);mean=sum(a*b for a,b in zip(x,w))/tot
    # midpoint of weighted median interval, deterministic even under reflection
    z=sorted(zip(x,w));z=[(a,b) for a,b in z if b>0]
    acc=Fraction(0)
    for i,(a,b) in enumerate(z):
        acc+=b
        if acc*2>=tot:
            med=Fraction(a) if acc*2>tot else Fraction(a+z[i+1][0],2)
            break
    eqmean=Fraction(sum(x),len(x));span=max(x)-min(x)
    return [Fraction(x[-1])-mean,Fraction(x[-1])-med,mean-eqmean],span
def proxbin(x,width):
    if width==0:return 2
    return 0 if 4*x<=-width else 1 if x<0 else 2 if not x else 3 if 4*x<width else 4
def proxy_fixture():
    from itertools import product
    count=0;dif=[0,0,0]
    for x in product(range(3),repeat=4):
        for w in product(range(3),repeat=4):
            a,r=proxy(x,w);b,t=proxy([3*v+5 for v in x],w);c,_=proxy([-v for v in x],w)
            assert t==3*r and b==[3*v for v in a] and c==[-v for v in a]
            assert proxy(x,[5*v for v in w])==(a,r)
            assert proxy(x,[1]*4)[0][2]==0 and all(abs(v)<=r for v in a)
            d,_=proxy(x,w[1:]+w[:1]);dif=[v+int(proxbin(a[j],r)!=proxbin(d[j],r)) for j,v in enumerate(dif)]
            count+=1
    return count,dif

def trans(prev,curr):
    C,H,L,O,_=prev;c,h,l,o,_=curr
    assert L<=H and l<=c<=h
    up=h>H;down=l<L;inside=L<=c<=H
    return [1 if h>H and l>L else -1 if h<H and l<L else 0,1 if c>H else -1 if c<L else 0,1 if inside and up and not down else -1 if inside and down and not up else 0]
def contrast(v):
    assert len(v)==8
    return sum(v[4:])-sum(v[:4])
def prior_fixture():
    from itertools import product
    count=dist=geo=0
    for v in product((-1,0,1),repeat=8):
        z=contrast(v);assert contrast(v[::-1])==-z and contrast([-x for x in v])==-z
        dist+=agebin(z)!=agebin(contrast(v[1:]+v[:1]));count+=1
    for L in range(-2,3):
        for H in range(L,3):
            for l in range(-2,3):
                for h in range(l,3):
                    for c in range(l,h+1):
                        a=(L,H,L,L,0);b=(c,h,l,c,0);v=trans(a,b)
                        p=lambda x:tuple(3*z+7 for z in x[:4])+(0,)
                        assert trans(p(a),p(b))==v
                        assert trans((-L,-L,-H,-L,0),(-c,-l,-h,-c,0))==[-x for x in v]
                        assert not v[2] or not v[1]
                        geo+=1
    return count,dist,geo

def gap_body(prev,curr):
    C=prev[0];c,h,l,o,_=curr
    g=o-C;b=c-o
    assert g+b==c-C
    return [sg(g),sg(b),sg(g) if g*b<0 else 0]
def gap_fixture():
    from itertools import product
    count=0;diff=[0,0,0]
    for C,o,c in product(range(-2,3),repeat=3):
        a=(C,C,C,C,0);b=(c,max(c,o),min(c,o),o,0)
        z=gap_body(a,b)
        assert z==[sg(o-C),sg(c-o),sg(o-C) if (o-C)*(c-o)<0 else 0]
        scale=lambda v:tuple(3*x+5 for x in v[:4])+(0,)
        assert gap_body(scale(a),scale(b))==z
        count+=1
    n=0
    for v in product((-1,0,1),repeat=8):
        assert contrast(v[::-1])==-contrast(v)
        diff[0]+=agebin(contrast(v))!=agebin(contrast(v[1:]+v[:1]))
        n+=1
    return count,n,diff[0]


def csign(current,ref,labels,sign):
    # All comparisons are against the 24 completed reference candles before current.
    idx=[j for j,z in enumerate(labels) if z==sign]
    u=Fraction(sum(v<current for v in ref),len(ref))
    return (Fraction(sum(ref[j]<current for j in idx),len(idx))-u) if idx else Fraction(0)
def polarity_features(curV,curA,vol,amp,labels,sign):
    v=csign(curV,vol,labels,sign);a=csign(curA,amp,labels,sign)
    return [v,a,v-a]
def polbin(x):
    return 0 if x<=Fraction(-1,4) else 1 if x<0 else 2 if not x else 3 if x<Fraction(1,4) else 4
def polarity_fixture():
    from itertools import product
    count=0;diff=[0,0,0]
    for x in product(range(3),repeat=4):
        for y in product(range(3),repeat=4):
            labels=[sg(v-1) for v in y]
            vol=list(x);amp=list(y);s=labels[-1]
            z=polarity_features(x[-1],y[-1],vol,amp,labels,s)
            rot=polarity_features(x[-1],y[-1],vol,amp,labels[1:]+labels[:1],s)
            assert all(-1<=v<=1 for v in z[:2]) and -2<=z[2]<=2
            assert polarity_features(x[-1]*3+7,y[-1]*5+4,[3*v+7 for v in vol],[5*v+4 for v in amp],labels,s)==z
            assert polarity_features(x[-1],y[-1],vol[::-1],amp[::-1],labels[::-1],s)==z
            assert polarity_features(x[-1],y[-1],vol,amp,[1]*4,1)==[0,0,0]
            for j in range(3):diff[j]+=polbin(z[j])!=polbin(rot[j])
            count+=1
    return count,diff

def wick_body(z):
    c,h,l,o,_=z
    return sg((h-max(c,o))-(min(c,o)-l)),sg(c-o)
def crosslag(a,b):
    x=sum(a[j-1]*b[j] for j in range(1,len(a)))
    y=sum(b[j-1]*a[j] for j in range(1,len(a)))
    return [x,y,x-y]
def wick_fixture():
    from itertools import product
    count=0;diff=[0,0,0]
    for a in product((-1,0,1),repeat=4):
        for b in product((-1,0,1),repeat=4):
            z=crosslag(a,b);r=crosslag(a,b[1:]+b[:1])
            assert crosslag(a[::-1],b[::-1])==[z[1],z[0],-z[2]]
            assert crosslag([-v for v in a],[-v for v in b])==z
            assert crosslag(b,a)==[z[1],z[0],-z[2]]
            for j in range(3):diff[j]+=agebin(z[j])!=agebin(r[j])
            count+=1
    geom=0
    for o,c,h,l in product(range(-2,3),repeat=4):
        if not l<=min(c,o)<=max(c,o)<=h:continue
        z=(c,h,l,o,0);a=wick_body(z)
        assert wick_body((3*c+7,3*h+7,3*l+7,3*o+7,0))==a
        assert wick_body((-c,-l,-h,-o,0))==tuple(-v for v in a)
        geom+=1
    return count,diff,geom


def level_cross(prev,curr):
    C,H,L,O,_=prev;c,h,l,o,_=curr
    # Signed count of thresholds crossed; equality uses the same strict rule at ends.
    def delta(k,den):return int(den*c>k)-int(den*o>k)
    q=sum(delta(4*L+j*(H-L),4) for j in (1,2,3))
    b=sum(delta(2*min(C,O)+j*abs(C-O),2) for j in (0,1,2))
    return q,b,q-b
def quantile_fixture():
    from itertools import product
    count=0;diff=[0,0,0]
    for L,H,C,O,c,o in product(range(-1,2),repeat=6):
        if not L<=min(C,O)<=max(C,O)<=H:continue
        p=(C,H,L,O,0);z=(c,max(c,o),min(c,o),o,0)
        a=level_cross(p,z)
        assert all(abs(v)<=3 for v in a[:2]) and abs(a[2])<=3
        assert level_cross(p,(o,z[1],z[2],c,0))==tuple(-v for v in a)
        f=lambda w:tuple(3*x+5 for x in w[:4])+(0,)
        assert level_cross(f(p),f(z))==a
        assert level_cross(p,(o,o,o,o,0))==(0,0,0)
        count+=1
    # Vary the level source while keeping the observed candle identical.
    n=0
    candles=[(c,max(c,o)+1,min(c,o)-1,o,0) for c,o in product(range(-1,2),repeat=2)]
    for p,q,z in product(candles,repeat=3):
        a,b=level_cross(p,z),level_cross(q,z)
        for j in range(3):diff[j]+=agebin(a[j])!=agebin(b[j])
        n+=1
    return count,n,diff


def iou(a,b,c,d):
    assert a<=b and c<=d
    u=max(b,d)-min(a,c)
    return Fraction(max(0,min(b,d)-max(a,c)),u) if u else Fraction(1)
def signed_iou(p,z):
    C,H,L,O,_=p;c,h,l,o,_=z
    r=iou(L,H,l,h)*sg(c-o);b=iou(min(C,O),max(C,O),min(c,o),max(c,o))*sg(c-o)
    return r,b,r-b
def ioubin(x):
    return 0 if x<=-2 else 1 if x<0 else 2 if not x else 3 if x<2 else 4
def iou_fixture():
    from itertools import product
    count=0;diff=[0,0,0]
    candles=[(c,max(c,o)+1,min(c,o)-1,o,0) for c,o in product(range(-1,2),repeat=2)]
    for p,q,z in product(candles,repeat=3):
        a,b=signed_iou(p,z),signed_iou(q,z)
        ff=lambda w:tuple(3*x+5 for x in w[:4])+(0,)
        rf=lambda w:(-w[0],-w[2],-w[1],-w[3],0)
        assert signed_iou(ff(p),ff(z))==a
        assert signed_iou(rf(p),rf(z))==tuple(-v for v in a)
        assert all(abs(v)<=1 for v in a)
        assert signed_iou(p,(z[3],z[1],z[2],z[0],0))==tuple(-v for v in a)
        for j in range(3):diff[j]+=a[j]!=b[j]
        count+=1
    assert iou(1,1,1,1)==1 and iou(1,1,2,2)==0 and iou(1,3,2,4)==Fraction(1,3)
    return count,diff

def depth(past,price):
    a=sum(l<=price<=h for c,h,l,o,_ in past);b=sum(min(c,o)<=price<=max(c,o) for c,h,l,o,_ in past)
    assert 0<=b<=a<=len(past)
    return (a,b,a-b)
def dbucket(x):
    return 0 if x==0 else 1 if x<=2 else 2 if x<=5 else 3 if x<=7 else 4
def depth_fixture():
    from itertools import product
    count=0;diff=[0,0,0]
    candles=[(-1,1,-1,0,0),(0,1,-1,0,0),(1,1,0,1,0),(-1,0,-1,-1,0)]
    for v in product(candles,repeat=5):
        a,b=v[:4],v[1:];p=v[-1][0];q=v[-2][0]
        d=depth(a,p);e=depth(b,q)
        aff=lambda z:tuple(3*x+7 for x in z[:4])+(0,)
        rev=lambda z:(-z[0],-z[2],-z[1],-z[3],0)
        assert depth([aff(z) for z in a],3*p+7)==d==depth([rev(z) for z in a],-p)==depth(a[::-1],p)
        assert d[0]==d[1]+d[2]
        for k in range(3):diff[k]+=dbucket(d[k]*2)!=dbucket(e[k]*2)
        count+=1
    assert depth([(0,2,-2,0,0)]*8,0)==(8,8,0) and depth([(0,2,-2,0,0)]*8,2)==(8,0,8)
    return count,diff
def turnvol(r,v):
    # Volume and sign at current bar only; neutral adjacent sign contributes no event.
    w=[x-6 for x in ranks(v[1:])]
    k=[sg(r[i])*sg(r[i-1]) for i in range(1,8)]
    a=[w[i] for i,x in enumerate(k) if x>0]
    b=[w[i] for i,x in enumerate(k) if x<0]
    x=sum(w[i]*sg(r[i+1]) for i,z in enumerate(k) if z>0)
    y=sum(w[i]*sg(r[i+1]) for i,z in enumerate(k) if z<0)
    gap=Fraction(sum(a),len(a))-Fraction(sum(b),len(b)) if a and b else Fraction(0)
    return (x,y,gap)
def tvbin(x):
    return 0 if x<=-6 else 1 if x<0 else 2 if not x else 3 if x<6 else 4
def tvfixture():
    from itertools import product
    count=0;dist=[0,0,0]
    for r in product((-1,0,1),repeat=8):
        v=[r[i]+2*r[(i+3)%8]+3 for i in range(8)]
        a=turnvol(r,v);b=turnvol(r,v[1:]+v[:1])
        assert a==turnvol(r,[3*x+7 for x in v])
        assert turnvol([-x for x in r],v)==(-a[0],-a[1],a[2])
        for j in range(3):dist[j]+=tvbin(a[j])!=tvbin(b[j])
        count+=1
    assert turnvol([1]*8,[1]*8)==(0,0,0)
    return count,dist
def features(rs,i):
    r=[ret(rs,j) for j in range(i-7,i+1)];s=int(r[-1]>0);n=sum(x>0 for x in r)
    v=[rs[j][4] for j in range(i-7,i+1)]; av=list(map(abs,r))
    ran=[(rs[j][1]-rs[j][2])*10**6//rs[j-1][0] for j in range(i-7,i+1)]
    dv=[rs[j][4]-rs[j-1][4] for j in range(i-7,i+1)]
    lag1=[rs[j][4] for j in range(i-8,i)];lag7=[rs[j][4] for j in range(i-14,i-6)]
    rot=v[1:]+v[:1]
    pr=[top([ret(rs,k) for k in range(j-16,j)],r[j-i+7]) for j in range(i-7,i+1)]
    vr=[top([rs[k][4] for k in range(j-16,j)],rs[j][4]) for j in range(i-7,i+1)]
    ag=agediff(pr,vr);ar=agediff(pr,vr[1:]+vr[:1])
    rv=[];rsft=[];rr=[];rrs=[]
    for j in range(i-7,i+1):
        rv.append(phase_rank(rs[j][4],[rs[j-k*24][4] for k in range(1,6)]))
        rsft.append(phase_rank(rs[j][4],[rs[j-(k*24-12)][4] for k in range(1,6)]))
        rr.append(phase_rank(abs(ret(rs,j)),[abs(ret(rs,j-k*24)) for k in range(1,6)]))
        rrs.append(phase_rank(abs(ret(rs,j)),[abs(ret(rs,j-(k*24-12))) for k in range(1,6)]))
    p=phase_summary(r,rv,rr);q=phase_summary(r,rsft,rrs)
    extra=[(6 if j==0 else 5)*s+phasebin(j,z) for j in range(3) for z in (p[j],q[j])]
    x=[rs[j][0] for j in range(i-7,i+1)];zz,width=proxy(x,v);zr,_=proxy(x,rot);ze,_=proxy(x,[1]*8)
    prox=[5*s+proxbin(q,width) for j in range(3) for q in (zz[j],zr[j])]+[5*s+proxbin(ze[j],width) for j in (0,1)]
    vv=[trans(rs[j-1],rs[j]) for j in range(i-7,i+1)];zz=[[z[k] for z in vv] for k in range(3)];prc=[5*s+agebin(contrast(w)) for a in zz for w in (a,a[1:]+a[:1])]
    gg=[gap_body(rs[j-1],rs[j]) for j in range(i-7,i+1)]
    gc=[[z[k] for z in gg] for k in range(3)]
    gp=[5*s+agebin(contrast(w)) for a in gc for w in (a,a[1:]+a[:1])]
    past=list(range(i-24,i));labs=[sg(ret(rs,j)) for j in past];pv=[rs[j][4] for j in past];pa=[abs(ret(rs,j)) for j in past];p=polarity_features(v[-1],av[-1],pv,pa,labs,sg(r[-1]));rotp=polarity_features(v[-1],av[-1],pv,pa,labs[1:]+labs[:1],sg(r[-1]));pol=[5*s+polbin(z) for j in range(3) for z in (p[j],rotp[j])]
    wb=[wick_body(rs[j]) for j in range(i-7,i+1)];a,b=map(list,zip(*wb));cl=crosslag(a,b);cr=crosslag(a,b[1:]+b[:1]);wc=[5*s+agebin(z) for j in range(3) for z in (cl[j],cr[j])]
    qa=[level_cross(rs[j-1],rs[j]) for j in range(i-7,i+1)];qb=[level_cross(rs[j-2],rs[j]) for j in range(i-7,i+1)];qc=[5*s+agebin(sum(q[k] for q in z)) for k in range(3) for z in (qa,qb)]
    ia=[signed_iou(rs[j-1],rs[j]) for j in range(i-7,i+1)];ib=[signed_iou(rs[j-2],rs[j]) for j in range(i-7,i+1)];ic=[5*s+ioubin(sum(q[k] for q in z)) for k in range(3) for z in (ia,ib)]
    da=depth(rs[i-8:i],rs[i][0]);db=depth(rs[i-9:i-1],rs[i-1][0]);dc=[5*s+dbucket(z) for k in range(3) for z in (da[k],db[k])]
    tv=turnvol(r,v);tr=turnvol(r,rot);tc=[5*s+tvbin(z) for k in range(3) for z in (tv[k],tr[k])]
    return (s,9*s+n,*(4*s+bin4(tau(a,b)) for a,b in [(r,v),(av,v),(ran,v),(r,dv),(r,rot),(av,rot),(r,lag1),(r,lag7)]),*(4*s+dbin(disp(a,b,p),p) for a,b,p in [(r,v,1),(r,rot,1),(r,v,2),(r,rot,2),(ran,v,1),(ran,rot,1),(ran,v,2),(ran,rot,2)]),*(5*s+agebin(z) for j in range(3) for z in (ag[j],ar[j])),*extra,*prox,*prc,*gp,*pol,*wc,*qc,*ic,*dc,*tc)
def fixture():
    from itertools import product
    vs=list(product(range(3),repeat=4));n=dist=dd1=dd2=0;age_dist=[0,0,0]
    for a in vs:
        for b in vs:
            z=tau(a,b)
            assert z==tau(a,tuple(3*x+17 for x in b))==tau(b,a)==tau(a[::-1],b[::-1])
            assert -z==tau(a,tuple(-x for x in b))
            dist+=z!=tau(a,b[1:]+b[:1]);n+=1
            for p in (1,2):
                d=disp(a,b,p);assert d==disp(a,tuple(3*x+17 for x in b),p)==disp(b,a,p)==disp(a[::-1],b[::-1],p)
                assert 0<=dbin(d,p,4)<4
            dd1+=disp(a,b,1)!=disp(a,b[1:]+b[:1],1)
            dd2+=disp(a,b,2)!=disp(a,b[1:]+b[:1],2)
            x=[top([-1,0,1,1],v) for v in a];y=[top([-1,0,1,1],v) for v in b]
            z=agediff(x,y);rot=agediff(x,y[1:]+y[:1]);assert z==[-v for v in agediff(y,x)]
            assert ages([0,0,0,0,1,1,0,0])==[1,3,1] and ages([0]*8)==[8]*3
            for j in range(3):age_dist[j]+=agebin(z[j])!=agebin(rot[j])
    assert tau([1,2,3,4],[1,2,3,4])==6 and tau([1,2,3,4],[4,3,2,1])==-6 and tau([0,0],[1,2])==0
    phase_n=0
    for v in product(range(3),repeat=6):
        x=v[-1];a=v[:5];rank=phase_rank(x,a)
        assert 0<=rank<=5 and rank==phase_rank(3*x+4,[3*y+4 for y in a])==phase_rank(x,a[::-1])
        phase_n+=1
    assert phase_summary([1,-1]*4,[0,5]*4,[0,5]*4)==[5,-40,0]
    return dict(turnVolumeFixture=tvfixture(),depthFixture=depth_fixture(),iouFixture=iou_fixture(),quantileFixture=quantile_fixture(),wickFixture=wick_fixture(),polarityFixture=polarity_fixture(),gapFixture=gap_fixture(),priorFixture=prior_fixture(),proxyFixtures=proxy_fixture(),phaseFixtures=phase_n,n=n,rotDistinct=dist,dispL1Distinct=dd1,dispL2Distinct=dd2,ageDistinct=age_dist)
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    bases=[];prefix=0
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            f=features(z,i)
            assert all(0<=v<k for v,k in zip(f,KEYS))
            if i%31==0:assert f==features(z[:i+1],i);prefix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),f))
    def split(lo,hi):
        b=[z for z in bases if lo<=z[0]<hi]
        return np.array([z[1] for z in b]),np.array([z[2] for z in b])
    y,x=split(0,stamp(2018,7));assert len(y)==4215
    cy,cx=split(stamp(2018,7),stamp(2019,1));assert len(cy)==4416
    def fit(y,x,j,k):
        c=np.stack([np.bincount(x[y==b,j],minlength=k) for b in (0,1)])
        n=np.bincount(y,minlength=2);assert np.all(c.sum(axis=1)==n)
        p=(c+4/k)/(n[:,None]+4)
        return (p[1]>p[0]).astype(int),np.min(c,axis=0)>=5
    models=[fit(y,x,j,k) for j,k in enumerate(KEYS)]
    cm=[fit(cy,cx,j,k) for j,k in enumerate(KEYS)]
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        ty,tx=split(lo,hi);assert len(ty)==1335
        raw=np.array([v[tx[:,j]] for j,(v,s) in enumerate(models)],dtype=int);base=raw[0].copy()
        for j in range(2,len(models)):raw[j]=np.where(models[j][1][tx[:,j]],raw[j],base)
        n=len(ty)
        rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
        def lower(diff):
            dd=diff[ix]; vals=.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1)
            return float(np.sort(vals)[50])
        def cmp(a,b):
            diff=(a==ty).astype(int)-(b==ty).astype(int)
            return dict(delta=ba(diff,ty),lower=lower(diff),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()),byClass=[dict(R=int(((diff==1)&(ty==j)).sum()),D=int(((diff==-1)&(ty==j)).sum())) for j in (0,1)])
        scores=[]
        for j,name in enumerate(NAMES):
            v=raw[j];m=dict(name=name,ba=ba(v==ty,ty))
            if j>=2:
                z=tx[:,j];size=KEYS[j];r0=np.bincount(z[ty==0],minlength=size)/(2*(ty==0).sum());r1=np.bincount(z[ty==1],minlength=size)/(2*(ty==1).sum())
                cap=np.maximum(r0,r1);dual=models[j][1]&cm[j][1];fallback=(base==ty)&~dual[z]
                m.update(absoluteLower=lower((v==ty).astype(int)),vsLAST=cmp(v,base),vsCOUNT=cmp(v,raw[1]),vsSIGNED=cmp(v,raw[2]),vsROT=cmp(v,raw[6]),vsABSROT=cmp(v,raw[7]),vsMatchedRotation=cmp(v,raw[j+1 if j%2==0 else j-1]) if (10<=j<36 or j>=38) else None,covered=int(models[j][1][z].sum()),dual=int(dual[z].sum()),oracle=float(cap.sum()),oracleDual=float(cap[dual].sum()+ba(fallback,ty)),differentCodeFromSIGNED=int((tx[:,j]!=tx[:,2]).sum()))
                assert m["oracleDual"]<=m["oracle"]+1e-12
            scores.append(m)
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=scores))
    return dict(train=len(y),cal=len(cy),fixtures=fixture(),prefix=prefix,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))


