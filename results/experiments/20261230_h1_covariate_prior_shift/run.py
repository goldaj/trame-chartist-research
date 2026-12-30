"""Native H1 opening discontinuity and candle body interaction."""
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




















NAMES=["LAST","COUNT8","PAIR","CHAIN","TRI","REL-CENTER","OLDER","SWAP","LEGAL","BPAIR","BCHAIN","BTRI","BCENTER","BOLDER","BSWAP","BLEGAL","DISJOINT-MASK","GAP3","BODY3","GAP-BODY","GAP-DOM","GAP-LAG","GAP-LAG7","GAP-COUNT8","GAP-ABS"]
KEYS=[2,18,6,18,54,54,54,54,54,6,18,54,54,54,54,54,16,6,6,18,18,18,18,18,4]
def ba(ok,y):
    return float(.5*(ok[y==0].mean()+ok[y==1].mean()))
def rel(a,b):
    return 0 if a[1]<b[0] else 2 if a[0]>b[1] else 1
def tri(a,b,c):
    return 9*rel(a,b)+3*rel(b,c)+rel(a,c)
def inv(k):
    return 9*(2-(k//3)%3)+3*(2-k//9)+(2-k%3)
def body(z):
    return min(z[0],z[3]),max(z[0],z[3])
def cmp3(a,b=0):return 2 if a>b else 0 if a<b else 1
def gb(rs,i):
    g=rs[i][3]-rs[i-1][0]; b=rs[i][0]-rs[i][3]
    assert g+b==rs[i][0]-rs[i-1][0]
    return g,b
def parent_features(rs,i):
    sign=int(rs[i][0]>rs[i-1][0])
    z=[x[0] for x in rs[i-8:i+1]];bits=sum(z[j]>z[j-1] for j in range(1,9))
    v=[(x[2],x[1]) for x in rs[i-2:i+1]]
    shape=[(x[2]-x[0],x[1]-x[0]) for x in rs[i-2:i+1]]
    old=[(x[2],x[1]) for x in rs[i-5:i-2]]
    b=[body(x) for x in rs[i-2:i+1]]
    bc=[tuple(y-x[0] for y in body(x)) for x in rs[i-2:i+1]]
    bo=[body(x) for x in rs[i-5:i-2]]
    k=tri(*v);t=tri(*b);m=0
    for bit,(a,c) in enumerate(((0,1),(1,2),(0,2))):
        pr,qr=rel(v[a],v[c]),rel(b[a],b[c])
        assert pr==1 or pr==qr
        m+=int(pr!=qr)*2**bit
    g,p=gb(rs,i);gl,_=gb(rs,i-1); gr,_=gb(rs,i-7)
    count=sum(gb(rs,j)[0]!=0 for j in range(i-7,i+1))
    return (sign,9*sign+bits,3*sign+rel(v[1],v[2]),9*sign+3*rel(v[0],v[1])+rel(v[1],v[2]),27*sign+k,27*sign+tri(*shape),27*sign+tri(*old),27*sign+inv(k),27*sign+k,3*sign+rel(b[1],b[2]),9*sign+3*rel(b[0],b[1])+rel(b[1],b[2]),27*sign+t,27*sign+tri(*bc),27*sign+tri(*bo),27*sign+inv(t),27*sign+t,8*sign+m,3*sign+cmp3(g),3*sign+cmp3(p),9*sign+3*cmp3(g)+cmp3(p),9*sign+3*cmp3(g)+cmp3(abs(g),abs(p)),9*sign+3*cmp3(gl)+cmp3(p),9*sign+3*cmp3(gr)+cmp3(p),9*sign+count,2*sign+int(g!=0))
NAMES += ["EXTREME-PAIR","OUT-MASK","OUT-CLOSE","REENTRY-MASK","EXTENT-DOM","WIDTH","OVERLAP","DOM-CLOSE","DOM-LAG1","DOM-LAG7"]
KEYS += [18,8,24,8,6,6,6,18,18,18]
def loc(c,p):return 0 if c<p[2] else 2 if c>p[1] else 1
def ext(r,p):
    up=max(0,r[1]-p[1]);dn=max(0,p[2]-r[2]);m=int(up>0)+2*int(dn>0);c=loc(r[0],p)
    k=3*cmp3(r[1],p[1])+cmp3(r[2],p[2]);w=cmp3(r[1]-r[2],p[1]-p[2])
    z=max(0,min(r[1],p[1])-max(r[2],p[2]));ov=0 if z==0 else 2 if z==p[1]-p[2] else 1
    d=cmp3(up,dn);re=m if c==1 else 0
    return (k,m,3*m+c,re,d,w,ov,3*d+c)
def features(rs,i):
    b=parent_features(rs,i);sign=b[0];r,p=rs[i],rs[i-1];x=ext(r,p)
    return b+tuple(k*sign+v for k,v in zip((9,4,12,4,3,3,3,9),x))+(9*sign+3*ext(rs[i-1],rs[i-2])[4]+loc(r[0],p),9*sign+3*ext(rs[i-7],rs[i-8])[4]+loc(r[0],p))
base_features=features
NAMES += ["MEAN-MAG","MED-MAG","MEAN-COUNT","MEAN-ROT","MEAN-LAG7","SUM-MAG","MAG-COUNT"]
KEYS += [8,8,24,8,8,6,6]
def stats(s,a):
    x=[[v for v,k in zip(a,s) if k==j] for j in (0,1)]
    if not all(x):return (3,3)
    def mean(v):return sum(v)/len(v)
    def median(v):
        v=sorted(v);i=len(v)//2
        return v[i] if len(v)%2 else (v[i-1]+v[i])/2
    return cmp3(mean(x[1]),mean(x[0])),cmp3(median(x[1]),median(x[0]))
def features(rs,i):
    b=base_features(rs,i);last=b[0]
    r=[(rs[k][0]-rs[k-1][0])/rs[k-1][0] for k in range(i-7,i+1)]
    s=[int(v>0) for v in r];a=list(map(abs,r));x=stats(s,a);count=cmp3(sum(s),4)
    rot=stats(s,a[1:]+a[:1])[0]
    lag=stats(s,[abs((rs[k][0]-rs[k-1][0])/rs[k-1][0]) for k in range(i-14,i-6)])[0]
    return b+(4*last+x[0],4*last+x[1],12*last+3*x[0]+count,4*last+rot,4*last+lag,3*last+cmp3(sum(r)),3*last+count)
def magnitude_fixtures():
    a=[1,3,7,9,15,21,35,63]
    for mask in range(256):
        s=[(mask>>j)&1 for j in range(8)];x=stats(s,a)
        assert x==stats(s,[2*v for v in a])==stats(s[::-1],a[::-1])
        if mask in (0,255):assert x==(3,3)
    assert stats([0,0,0,1],[2,2,2,2])[0]==1
    return 257
mag_features=features
RUN_NAMES=["RUN","TRANS","RUN-COUNT","RUN-TRANS","RUN-ROT","RUN-LAG7","TRANS-LAG7","RUN-CAP3"]
RUN_KEYS=[16,16,144,128,16,16,16,6]
NAMES+=RUN_NAMES+[x+"-LEGAL" for x in RUN_NAMES]
KEYS+=RUN_KEYS+RUN_KEYS
def rt(s):
    l=1
    for j in range(7,0,-1):
        if s[j]!=s[j-1]:break
        l+=1
    return l,sum(s[j]!=s[j-1] for j in range(1,8))
def rcode(s,lag):
    last=s[7];h=sum(s);l,t=rt(s);ll,lt=rt(lag);lr=rt(s[1:]+s[:1])[0]
    return (8*last+l-1,8*last+t,72*last+9*(l-1)+h,64*last+8*(l-1)+t,8*last+lr-1,8*last+ll-1,8*last+lt,3*last+min(l,3)-1)
RUN_LEGAL=[set() for _ in RUN_NAMES]
for mask in range(32768):
    s=[(mask>>j)&1 for j in range(15)];v=rcode(s[7:],s[:8])
    for j,k in enumerate(v):assert 0<=k<RUN_KEYS[j];RUN_LEGAL[j].add(k)
for g,k in zip(RUN_LEGAL,RUN_KEYS):assert sum(z<k/2 for z in g)*2==len(g)
def features(rs,i):
    b=mag_features(rs,i);w=[int(rs[k][0]>rs[k-1][0]) for k in range(i-14,i+1)];r=rcode(w[7:],w[:8]);assert all(v in RUN_LEGAL[j] for j,v in enumerate(r));return b+r+r
def run_fixtures():
    for mask in range(256):
        s=[(mask>>j)&1 for j in range(8)];l,t=rt(s)
        assert 1<=l<=8 and 0<=t<=7 and ((l==8)==(t==0)) and rt([1-x for x in s])==(l,t) and rt(s[::-1])[1]==t and sum(s)==sum(s[1:]+s[:1])
    return 256+32768

from fractions import Fraction
from itertools import product
WICK_NAMES=["WICK-SIGN","WICK-RANK8","CLOSEPOS-RANK8","TOTAL-RANK8","ABS-RANK8","WICK-LAG7","WICK-ALIGN8","WICK-ALIGN-ROT"]
NAMES+=WICK_NAMES
KEYS += [6,34,34,34,34,34,18,18]
wick_parent=features
def wt(r):
    c,h,l,o=r[:4]
    if h==l:return (Fraction(0),)*3
    return Fraction(o+c-h-l,h-l),Fraction(h-l-abs(c-o),h-l),Fraction(2*c-h-l,h-l)
def percentile(v,old):
    return sum(2*int(z<v)+int(z==v) for z in old)
def align(w,s):return sum(int(a*b>0) for a,b in zip(w,s))
def features(rs,i):
    b=wick_parent(rs,i);l=b[0]
    z=[wt(r) for r in rs[i-15:i+1]]
    w,t,p=z[-1];past=z[-9:-1]
    pw,pt,pp=zip(*past)
    lag=percentile(z[8][0],[a[0] for a in z[:8]])
    v=[a[0] for a in z[-8:]]
    q=[(rs[k][0]-rs[k-1][0]) for k in range(i-7,i+1)]
    return b+(3*l+cmp3(w),17*l+percentile(w,pw),17*l+percentile(p,pp),17*l+percentile(t,pt),17*l+percentile(abs(w),list(map(abs,pw))),17*l+lag,9*l+align(v,q),9*l+align(v[1:]+v[:1],q))
def wick_fixtures():
    n=0
    for l in range(1,8):
        for h in range(l,8):
            for o in range(l,h+1):
                for c in range(l,h+1):
                    r=(c,h,l,o);w,t,p=wt(r)
                    assert abs(w)<=t<=1 and -1<=p<=1
                    assert wt(tuple(3*v+17 for v in r))==(w,t,p)
                    assert wt((o,h,l,c))[:2]==(w,t)
                    assert wt((-c,-l,-h,-o))==(-w,t,-p)
                    if h>l:assert w==(p+Fraction(2*o-h-l,h-l))/2
                    else:assert (w,t,p)==(0,0,0)
                    n+=1
    for x in product(range(-1,2),repeat=8):
        for q in range(-1,2):
            a=percentile(q,x);assert 0<=a<=16 and percentile(q,x[::-1])==a and percentile(-q,[-u for u in x])==16-a;n+=1
    for a in product(range(-1,2),repeat=4):
        for b in product(range(-1,2),repeat=4):
            x=align(a,b);assert 0<=x<=4 and x==align(a[::-1],b[::-1]) and x==align([-v for v in a],[-v for v in b])
            n+=1
    assert align([0,1,-1,0],[1,1,-1,-1])==2
    return n+1

RV_NAMES=["RV-RANGE3","RV-VOL3","RV-DIFF3","RV-JOINT3","RV-DIFF-LAG7","RV-JOINT-LAG7","RV-RANGE17","RV-VOL17"]
NAMES+=RV_NAMES
KEYS += [6,6,10,18,10,18,34,34]
rv_parent=features
def rv_range(r):
    c,h,l,o=r[:4]
    assert o>0 and l<=min(c,o)<=max(c,o)<=h
    return Fraction(h-l,o)
def rv_quantile(v,past):
    q=percentile(v,past);assert 0<=q<=16
    return min(2,3*q//16),q
def rv_codes(last,r,v,l,rr,vv):
    return (3*last+r,3*last+v,5*last+r-v+2,9*last+3*r+v,5*last+r-l+2,9*last+3*r+l,17*last+rr,17*last+vv)
def features(rs,i):
    b=rv_parent(rs,i);l=b[0]
    z=rs[i-8:i];r,rr=rv_quantile(rv_range(rs[i]),[rv_range(q) for q in z]);v,vv=rv_quantile(rs[i][4],[q[4] for q in z])
    lag,_=rv_quantile(rs[i-7][4],[q[4] for q in rs[i-15:i-7]])
    return b+rv_codes(l,r,v,lag,rr,vv)
def rv_fixtures():
    n=0
    for z in product(range(3),repeat=8):
        for v in range(3):
            r,q=rv_quantile(v,z);assert 0<=r<=2 and 0<=q<=16
            assert rv_quantile(7*v,[7*x for x in z])==(r,q)
            n+=1
    for l in range(1,6):
        for h in range(l,6):
            for o in range(l,h+1):
                for c in range(l,h+1):
                    assert rv_range((c,h,l,o))==rv_range((5*c,5*h,5*l,5*o));n+=1
    for last,r,v,l in product(range(2),range(3),range(3),range(3)):
        a=rv_codes(last,r,v,l,0,16);assert all(0<=x<k for x,k in zip(a,KEYS[66:]))
        if v==l:assert a[2]==a[4] and a[3]==a[5]
        n+=1
    return n

PER_NAMES=["PER-2","PER-3","PER-CMP","PER-JOINT","PER-CMP-ROT","PER-CMP-LAG7","PER-PHASE","PER-PHASE-ROT","PER-PHASE-LAG7"]
NAMES+=PER_NAMES
KEYS += [6,6,6,18,6,6,10,10,10]
period_parent=features
def period(s):
    m2=sum(s[j]!=s[j-2] for j in range(2,8));m3=sum(s[j]!=s[j-3] for j in range(3,8))
    a,b,c=cmp3(2*m2,6),cmp3(2*m3,5),cmp3(5*m2,6*m3)
    v2,v3=s[6],s[5]
    phase=4 if c==1 else (v2 if c==0 else v3)+2*int(v2!=v3)
    assert 0<=phase<5
    return a,b,c,phase,m2,m3
def features(rs,i):
    b=period_parent(rs,i);last=b[0]
    w=[int(rs[k][0]>rs[k-1][0]) for k in range(i-14,i+1)]
    s=w[7:];lag=w[:8];a=period(s);r=period(s[1:]+s[:1]);l=period(lag)
    return b+(3*last+a[0],3*last+a[1],3*last+a[2],9*last+3*a[0]+a[1],3*last+r[2],3*last+l[2],5*last+a[3],5*last+r[3],5*last+l[3])
def period_fixtures():
    rot=0
    for mask in range(256):
        s=[(mask>>j)&1 for j in range(8)]
        a,b,c,r=period(s),period(s[::-1]),period([1-v for v in s]),period(s[1:]+s[:1])
        assert a[:3]==b[:3]==c[:3] and a[4:]==b[4:]
        assert (a[4]==0)==all(s[j]==s[j-2] for j in range(2,8))
        assert (a[5]==0)==all(s[j]==s[j-3] for j in range(3,8))
        rot+=int(a[2]!=r[2])
    assert rot>0
    return 256,rot


def capacity(train_y,train_keys,cal_y,cal_keys,test_y,test_keys,base):
    from collections import Counter,defaultdict
    tr=defaultdict(Counter);ca=defaultdict(Counter);te=defaultdict(Counter)
    for k,y in zip(train_keys,train_y):tr[k][int(y)]+=1
    for k,y in zip(cal_keys,cal_y):ca[k][int(y)]+=1
    for k,y,b in zip(test_keys,test_y,base):
        assert k[0]==int(b)
        te[k][int(y)]+=1
    n0=int((test_y==0).sum());n1=int((test_y==1).sum())
    def evaluate(minimum,mode):
        total=0.;supported=0;cells=0
        for k,c in te.items():
            a,b=c[0]/n0,c[1]/n1
            ok=minimum==0 or (mode=='CAL' and min(ca[k][0],ca[k][1])>=minimum) or (mode=='BOTH' and min(ca[k][0],ca[k][1],tr[k][0],tr[k][1])>=minimum)
            total+=max(a,b) if ok else (b if k[0] else a)
            supported+=sum(c.values()) if ok else 0
            cells+=int(ok)
        return dict(ceiling=total/2,supported=supported,cells=cells)
    return dict(trainCells=len(set(train_keys)),calCells=len(set(cal_keys)),testCells=len(te),unseenTrain=sum(sum(c.values()) for k,c in te.items() if not tr[k]),unseenCal=sum(sum(c.values()) for k,c in te.items() if not ca[k]),mixedOrigins=sum(sum(c.values()) for c in te.values() if min(c[0],c[1])>0),mixedCells=sum(min(c[0],c[1])>0 for c in te.values()),free=evaluate(0,'CAL'),cal1=evaluate(1,'CAL'),cal5=evaluate(5,'CAL'),both5=evaluate(5,'BOTH'))
def capacity_keys(x,raw):
    def pack(a):return [tuple(map(int,z)) for z in a]
    # fixed signatures; all conditioned on fitted LAST
    return dict(LAST=pack(raw[0:1].T),COUNT=pack(np.stack([raw[0],raw.sum(axis=0)],axis=1)),RUN=pack(np.stack([raw[0],x[:,42],x[:,43]],axis=1)),COMPACT=pack(np.stack([raw[0],x[:,1],x[:,42],x[:,58],x[:,66]],axis=1)),BINARY=pack(raw.T),TOKENS=pack(np.column_stack([raw[0],x])))
def capacity_fixtures():
    from itertools import product
    n=0
    k=[(0,0),(0,0),(1,1),(1,1)]
    for y in product(range(2),repeat=4):
        if len(set(y))<2:continue
        y=np.array(y);b=np.array([0,0,1,1]);d=capacity(y,k,y,k,y,k,b)
        brute=max(ba(np.array([a,a,c,c])==y,y) for a,c in product(range(2),repeat=2))
        assert abs(d['free']['ceiling']-brute)<1e-12
        assert abs(d['both5']['ceiling']-ba(b==y,y))<1e-12
        n+=1
    return n


def compact_predict(y,tr,cy,cal,te,shape,stable=False,shift=False):
    from collections import Counter,defaultdict
    def table(labels,keys):
        c=defaultdict(Counter)
        for k,l in zip(keys,labels):c[k][int(l)]+=1
        n=np.bincount(labels,minlength=2)
        return c,n
    def vote(t,k,m):
        c,n=t;a,b=c[k][0],c[k][1]
        if min(a,b)<m or a*n[1]==b*n[0]:return None
        return int(b*n[0]>a*n[1])
    if shift:cy=np.roll(cy,7)
    levels=[5,3] if shape=="HIER" else [5] if shape=="FULL" else [3]
    pred=[];usage=Counter()
    for k in te:
        pred.append(k[0])
    for j in levels[::-1]:
        t=table(y,[v[:j] for v in tr]);c=table(cy,[v[:j] for v in cal])
        m=len(cy)//2
        a=table(cy[:m],[v[:j] for v in cal[:m]]);b=table(cy[m:],[v[:j] for v in cal[m:]])
        for i,k in enumerate(te):
            z=k[:j];v=vote(c,z,5)
            if v is not None and vote(t,z,5)==v and (not stable or (vote(a,z,3)==v and vote(b,z,3)==v)):
                pred[i]=v
                usage[(i,j)]=1
    counts=Counter(max([j for j in levels if usage[(i,j)]]+[0]) for i in range(len(te)))
    return np.array(pred),dict(counts)
def compact_study(y,tr,cy,cal,ty,te,raw,seed):
    n=len(ty);rng=np.random.default_rng(seed);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
    yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
    def low(d):
        dd=d[ix];return float(np.sort(.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1))[50])
    def delta(p,base):
        d=(p==ty).astype(int)-(base==ty).astype(int)
        return dict(delta=ba(d,ty),lower=low(d),repairs=int((d==1).sum()),harms=int((d==-1).sum()),byClass=[dict(R=int(((d==1)&(ty==j)).sum()),D=int(((d==-1)&(ty==j)).sum())) for j in (0,1)])
    out=[]
    for shape in ("FULL","SHALLOW","HIER"):
        for stable in (False,True):
            for shift in (False,True):
                p,u=compact_predict(y,tr,cy,cal,te,shape,stable,shift)
                out.append(dict(name=shape+("-STABLE" if stable else "")+("-SHIFT" if shift else ""),ba=ba(p==ty,ty),absoluteLower=low((p==ty).astype(int)),usage=u,vsLAST=delta(p,raw[0]),vsCOUNT=delta(p,raw[1])))
    return dict(n=n,last=ba(raw[0]==ty,ty),count=ba(raw[1]==ty,ty),results=out)
def compact_fixtures():
    k=[(0,0,0,0,0)]*12+[(1,0,0,0,0)]*12
    y=np.array([0]*5+[1]*7+[0]*7+[1]*5)
    p,u=compact_predict(y,k,y,k,k,"HIER")
    assert list(p)==[1]*12+[0]*12 and u.get(5)==24
    p,u=compact_predict(y,k,y,k,k,"HIER",True)
    assert list(p)==[0]*12+[1]*12 and u.get(0)==24
    return 2


def switch_dp(labels, weights, init, K=8):
    neg=-10**18
    if not labels:return [0]+[neg]*K
    a=[[neg]*(K+1) for _ in range(2)]
    for v in (0,1):
        k=0 if init is None else int(init!=v)
        a[v][k]=weights[labels[0]]*int(v==labels[0])
    for y in labels[1:]:
        b=[[neg]*(K+1) for _ in range(2)]
        for v in (0,1):
            for k in range(K+1):
                q=max(a[v][k],a[1-v][k-1] if k else neg)
                if q>neg:b[v][k]=q+weights[y]*int(v==y)
        a=b
    return [max(a[0][k],a[1][k]) for k in range(K+1)]
def switch_merge(a,b):
    neg=-10**18
    return [max([a[j]+b[k-j] for j in range(k+1) if a[j]>neg and b[k-j]>neg]+[neg]) for k in range(len(a))]
def switch_fixtures():
    from itertools import product
    neg=-10**18;count=0
    for n in range(1,7):
        for y in product((0,1),repeat=n):
            for init in (None,0,1):
                dp=switch_dp(list(y),[13,27],init);br=[neg]*9
                for d in product((0,1),repeat=n):
                    k=int(init is not None and init!=d[0])+sum(a!=b for a,b in zip(d,d[1:]))
                    br[k]=max(br[k],sum([13,27][l] for v,l in zip(d,y) if v==l))
                assert dp==br
                count+=1
    for y in product((0,1),repeat=6):
        dp=switch_merge(switch_dp(list(y[:3]),[13,27],0),switch_dp(list(y[3:]),[13,27],1));br=[neg]*9
        for d in product((0,1),repeat=6):
            k=int(d[0]!=0)+int(d[3]!=1)+sum(d[j]!=d[j-1] for j in (1,2,4,5))
            br[k]=max(br[k],sum([13,27][l] for v,l in zip(d,y) if v==l))
        assert dp==br
        count+=1
    return count
def cell_switch_study(y,tr,cy,cal,ty,te,raw,caps):
    from collections import Counter,defaultdict
    n=len(ty);rng=np.random.default_rng(20261230);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
    yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
    def lower(d):
        dd=d[ix];return float(np.sort(.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1))[50])
    def delta(p,b):
        d=(p==ty).astype(int)-(b==ty).astype(int)
        return dict(lower=lower(d),repairs=int((d==1).sum()),damages=int((d==-1).sum()))
    out=[]
    weights=len(y)/(2*np.bincount(y,minlength=2))
    for name in ('COUNT','COMPACT'):
        def tab(yy,kk):
            m=defaultdict(Counter)
            for k,l in zip(kk,yy):m[k][int(l)]+=1
            return m
        tt,cc,rr=tab(y,tr[name]),tab(cy,cal[name]),tab(np.roll(cy,-7),cal[name])
        ncal=[int((cy==j).sum()) for j in (0,1)]
        def support(k):return min(tt[k][0],tt[k][1],cc[k][0],cc[k][1])>=5
        def init(k,rot):
            c=(rr if rot else cc)[k];a,b=c[0]*ncal[1],c[1]*ncal[0]
            return int(b>a) if a!=b else k[0]
        keys=te[name];groups=set(keys)
        assert all(k[0]==int(raw[0,i]) for i,k in enumerate(keys))
        supported=sum(support(k) for k in keys);sc=sum(support(k) for k in groups);assert supported==caps[name]['both5']['supported']
        def route(length,threshold,delay,rotation,shift):
            states={};p=[];sw=0;events=0
            def state(k):
                if k not in states and support(k): states[k]=[init(k,rotation),0.,0]
                return states.get(k)
            for i in range(length):
                j=i-delay
                if j>=shift and threshold!=math.inf:
                    s=state(keys[j])
                    if s is not None:
                        v=int(ty[j-shift]);s[1]=max(0.,s[1]+(1 if v!=s[0] else -1)*weights[v]);s[2]+=1;events+=1
                        if s[2]>=5 and s[1]>=threshold and sw<8:
                            s[:]=[1-s[0],0.,0];sw+=1
                s=state(keys[i]);p.append(keys[i][0] if s is None else s[0])
            assert sw<=8
            return np.array(p),sw,events
        specs=[('FROZEN',math.inf,1,False,0),('CUSUM3',3,1,False,0),('CUSUM6',6,1,False,0),('LAG7-3',3,7,False,0),('LAG7-6',6,7,False,0),('CALROT3',3,1,True,0),('CALROT6',6,1,True,0),('SHIFT7-3',3,1,False,7),('SHIFT7-6',6,1,False,7)]
        frozen=route(n,*specs[0][1:])[0];result=[];checks=0
        for nm,*args in specs:
            p,sw,events=route(n,*args)
            for k in [1,37,99,n//2,n-1]:
                assert np.array_equal(route(k,*args)[0],p[:k]);checks+=1
            result.append(dict(name=nm,ba=ba(p==ty,ty),switches=sw,events=events,vsLAST=delta(p,raw[0]),vsCOUNT=delta(p,raw[1]),vsFrozen=delta(p,frozen)))
        out.append(dict(name=name,supported=supported,supportedCells=sc,cells=len(groups),decisionPrefixes=checks,results=result))
    return out


def prior_shift_study(y,tr,cy,cal,ty,te,raw):
    from collections import Counter,defaultdict
    n=len(ty);rng=np.random.default_rng(20261230);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
    yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
    def delta(p,b):
        d=(p==ty).astype(int)-(b==ty).astype(int);dd=d[ix]
        return dict(lower=float(np.sort(.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1))[50]),repairs=int((d==1).sum()),damages=int((d==-1).sum()))
    trainprior=float(np.mean(y));checks=0
    for m in range(128):
        v=np.array([(m>>i)&1 for i in range(7)])
        cs=np.r_[0,np.cumsum(v)]
        for i in range(1,8):
            assert (cs[i]-cs[max(0,i-3)])/min(i,3)==v[max(0,i-3):i].mean();checks+=1
    out=[]
    for name in ('COUNT','COMPACT'):
        def tab(v,labels):
            m=defaultdict(Counter)
            for k,l in zip(v,labels):m[k][int(l)]+=1
            return m
        tt,cc=tab(tr[name],y),tab(cal[name],cy)
        def support(k):return min(tt[k][0],tt[k][1],cc[k][0],cc[k][1])>=5
        def post(k):
            a=tt[k];return (a[1]+4*trainprior)/(a[0]+a[1]+4) if support(k) else trainprior
        k=list(te[name]);p0=np.array([post(s) for s in k]);su=np.array([support(s) for s in k])
        base=np.where(su&(np.abs(p0-trainprior)>1e-12),(p0>trainprior).astype(int),raw[0])
        hist=np.array([post(s) for s in cal[name]]+list(p0));z=len(cy)
        def route(N,L,lag,mode):
            thresholds=[]
            for i in range(N):
                end=z+(0 if mode=='FROZEN' else max(0,i-lag+1));assert end<=z+i
                thresholds.append(trainprior if mode=='STATIC' else float(hist[max(0,end-L):end].mean()))
            th=np.array(thresholds);p=np.where(su[:N]&(np.abs(p0[:N]-th)>1e-12),(p0[:N]>th).astype(int),base[:N])
            return p,th
        results=[]
        for nm,L,lag,mode in [('STATIC',90,1,'STATIC'),('CAL90',90,1,'FROZEN'),('ONLINE90',90,1,'ONLINE'),('ONLINE180',180,1,'ONLINE'),('LAG7-90',90,7,'ONLINE')]:
            p,th=route(n,L,lag,mode)
            for i in [1,37,99,n//2,n-1]:
                a,b=route(i,L,lag,mode);assert np.array_equal(a,p[:i]) and np.array_equal(b,th[:i]);checks+=1
            results.append(dict(name=nm,ba=ba(p==ty,ty),changedBase=int((p!=base).sum()),vsLAST=delta(p,raw[0]),vsCOUNT=delta(p,raw[1]),vsBase=delta(p,base),meanPrior=float(th.mean()),minPrior=float(th.min()),maxPrior=float(th.max())))
        out.append(dict(name=name,support=int(su.sum()),trainPrior=trainprior,actualPrevalence=float(ty.mean()),results=results))
    return dict(checks=checks,variants=out)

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
    iv=[(a,b) for a in range(6) for b in range(a,6)];legal={tri(a,b,c) for a in iv for b in iv for c in iv};assert len(legal)==19
    models=[]
    for j,k in enumerate(KEYS):
        c=np.zeros((2,k));n=np.bincount(y,minlength=2)
        for label in (0,1):c[label]=np.bincount(x[y==label,j],minlength=k)
        assert np.all(c.sum(axis=1)==n)
        prior=np.array([4/len(RUN_LEGAL[j-50]) if z in RUN_LEGAL[j-50] else 0 for z in range(k)]) if 50<=j<58 else np.array([4/(2*len(legal)) if z%27 in legal else 0 for z in range(k)]) if j in (8,15) else np.full(k,4/k)
        p=(c+prior)/(n[:,None]+4);models.append(p[1]>p[0])
    fixtures=0
    import itertools
    for a,b,c in itertools.product(iv,repeat=3):
        k=tri(a,b,c);assert inv(k)==tri(c,b,a) and inv(inv(k))==k
        assert k==tri(*[tuple(v+17 for v in x) for x in (a,b,c)])
        if rel(a,b)==rel(b,c)!=1:assert rel(a,c)==rel(a,b)
        fixtures+=1
    contain=[(a,b) for a in iv for b in iv if a[0]<=b[0] and b[1]<=a[1]]
    for (a,b),(c,d) in itertools.product(contain,repeat=2):
        p,q=rel(a,c),rel(b,d)
        assert p==1 or p==q
        assert q==rel(tuple(3*v+17 for v in b),tuple(3*v+17 for v in d))
        fixtures+=1
    for o,c,h in itertools.product(range(1,9),repeat=3):
        g=o-h;p=c-o
        assert g+p==c-h
        assert (cmp3(g),cmp3(p),cmp3(abs(g),abs(p)))==(cmp3(3*g),cmp3(3*p),cmp3(abs(3*g),abs(3*p)))
        assert cmp3(g+p)==cmp3(c,h)
        fixtures+=1
    for a,b in itertools.product(iv,repeat=2):
        for c in range(a[0],a[1]+1):
            r=(c,a[1],a[0],c);p=(b[0],b[1],b[0],b[0]);v=ext(r,p)
            assert v==ext(tuple(3*z+17 for z in r),tuple(3*z+17 for z in p))
            assert v[1]==int(r[1]>p[1])+2*int(r[2]<p[2])
            assert v[3]==(v[1] if loc(c,p)==1 else 0)
            fixtures+=1

    fixtures+=magnitude_fixtures()+run_fixtures()
    wickfix=wick_fixtures();rvfix=rv_fixtures();perfix,perrot=period_fixtures()
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        ty,tx=split(lo,hi);assert len(ty)==1335
        raw=np.array([models[j][tx[:,j]] for j in range(len(models))],dtype=int)
        n=len(ty)
        rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
        def lower(diff):
            dd=diff[ix]; vals=.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1)
            return float(np.sort(vals)[50])
        def cmp(a,b):
            diff=(a==ty).astype(int)-(b==ty).astype(int)
            return dict(delta=ba(diff,ty),lower=lower(diff),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()),byClass=[dict(R=int(((diff==1)&(ty==j)).sum()),D=int(((diff==-1)&(ty==j)).sum())) for j in (0,1)])
        assert np.array_equal(raw[4],raw[7]) and np.array_equal(raw[11],raw[14])
        scores=[]
        for j,name in enumerate(NAMES):
            v=raw[j]
            scores.append(dict(name=name,ba=ba(v==ty,ty)) if j<25 else dict(name=name,ba=ba(v==ty,ty),absoluteLower=lower((v==ty).astype(int)),vsLAST=cmp(v,raw[0]),vsCOUNT=cmp(v,raw[1]),vsBODY=cmp(v,raw[18]),vsGAPBODY=cmp(v,raw[19])))

        for j in range(35,42):
            scores[j].update(vsROT=cmp(raw[j],raw[38]),vsLAG7=cmp(raw[j],raw[39]),vsMAGCOUNT=cmp(raw[j],raw[41]))
        for j in range(42,58):
            scores[j].update(vsROT=cmp(raw[j],raw[46 if j<50 else 54]),vsLAG7=cmp(raw[j],raw[47 if j<50 else 55]))
            if j>=50:scores[j].update(vsPARENT=cmp(raw[j],raw[j-8]))
        for j in range(58,66):
            scores[j].update(vsCLOSEPOS=cmp(raw[j],raw[60]),vsTOTAL=cmp(raw[j],raw[61]),vsLAG7=cmp(raw[j],raw[63]),vsROT=cmp(raw[j],raw[65]),codeDiffRank=int((tx[:,j]!=tx[:,59]).sum()) if 59<=j<=63 else None,alias=[NAMES[k] for k in range(j) if np.array_equal(raw[k],raw[j])])
        for j in range(66,74):
            scores[j].update(vsRange=cmp(raw[j],raw[66]),vsVol=cmp(raw[j],raw[67]),vsLag=cmp(raw[j],raw[70 if j in (68,70) else 71]),codeDiffLag=int((tx[:,j]!=tx[:,j+2]).sum()) if j in (68,69) else None,alias=[NAMES[k] for k in range(j) if np.array_equal(raw[k],raw[j])])
        for j in range(74,83):
            scores[j].update(vsROT=cmp(raw[j],raw[78 if j<80 else 81]),vsLAG7=cmp(raw[j],raw[79 if j<80 else 82]),vsTRANS=cmp(raw[j],raw[43]),codeDiffRot=int((tx[:,j]!=tx[:,78 if j<80 else 81]).sum()) if j in (76,80) else None,codeDiffLag=int((tx[:,j]!=tx[:,79 if j<80 else 82]).sum()) if j in (76,80) else None,alias=[NAMES[k] for k in range(j) if np.array_equal(raw[k],raw[j])])
        diag=dict(wickDistinct=len(set(tuple(v) for v in raw[58:66])),alignCodeDiff=int((tx[:,64]!=tx[:,65]).sum()),runRot=int((tx[:,42]!=tx[:,46]).sum()),runLag=int((tx[:,42]!=tx[:,47]).sum()),runDistinct=len(set(tuple(v) for v in raw[42:50])),legalDistinct=len(set(tuple(v) for v in raw[50:58])),meanRot=int((tx[:,35]!=tx[:,38]).sum()),meanLag=int((tx[:,35]!=tx[:,39]).sum()),meanMed=int((tx[:,35]!=tx[:,36]).sum()),absent=int((tx[:,35]%4==3).sum()),distinct=len(set(tuple(v) for v in raw[35:42])),classes=[int((ty==j).sum()) for j in range(2)])
        support=[dict(name=name,train=len(set(x[:,j])),test=len(set(tx[:,j])),unseen=int((~np.isin(tx[:,j],np.unique(x[:,j]))).sum())) for j,name in enumerate(NAMES)]
        ck=lambda z:capacity_keys(z,np.array([models[j][z[:,j]] for j in range(len(models))],dtype=int))
        trk,cak,tek=ck(x),ck(cx),capacity_keys(tx,raw)
        caps={name:capacity(y,trk[name],cy,cak[name],ty,tek[name],raw[0]) for name in tek}
        priors=prior_shift_study(y,trk,cy,cak,ty,tek,raw)
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,ba=[dict(name=z['name'],ba=z['ba']) for z in scores],priors=priors))
    return dict(periodfixtures=perfix,periodRotDiff=perrot,rvfixtures=rvfix,wickfixtures=wickfix,train=len(y),cal=len(cy),fixtures=fixtures,prefix=prefix,hashes=HASHES,budgets=[0,1,2,4,8],windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
