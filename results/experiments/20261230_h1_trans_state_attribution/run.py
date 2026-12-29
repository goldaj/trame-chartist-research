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
        prior=np.array([4/len(RUN_LEGAL[j-50]) if z in RUN_LEGAL[j-50] else 0 for z in range(k)]) if j>=50 else np.array([4/(2*len(legal)) if z%27 in legal else 0 for z in range(k)]) if j in (8,15) else np.full(k,4/k)
        p=(c+prior)/(n[:,None]+4);models.append(p[1]>p[0])
    # Frozen diagnostic, no model refit beyond parent's TRAIN.
    n=np.bincount(y,minlength=2)
    a=np.stack([np.bincount(x[y==k,43],minlength=16) for k in (0,1)])
    half=len(y)//2
    halves=[]
    for sl in (slice(0,half),slice(half,None)):
        yy,xx=y[sl],x[sl,43];nh=np.bincount(yy,minlength=2)
        cc=np.stack([np.bincount(xx[yy==k],minlength=16) for k in (0,1)])
        halves.append((nh,cc))
    def counts(yy,xx,m):
        out=[]
        for k in range(16):
            sel=xx[:,43]==k
            r=models[43][k];b=models[0][k//8]
            cnt=[int((sel&(yy==j)).sum()) for j in (0,1)]
            rr=[int((sel&(yy==j)&(r==j)&(b!=j)).sum()) for j in (0,1)]
            dd=[int((sel&(yy==j)&(r!=j)&(b==j)).sum()) for j in (0,1)]
            out.append(dict(code=k,classes=cnt,repair=rr,damage=dd))
        return out
    state=[]
    for k in range(16):
        # prior mass4/16=1/4 -> exact product after multiplying by 4
        v=int((int(4*a[1,k])+1)*(int(n[0])+4)-(int(4*a[0,k])+1)*(int(n[1])+4))
        assert (v>0)==models[43][k]
        hh=[]
        for nh,cc in halves:
            d=(int(4*cc[1,k])+1)*(int(nh[0])+4)-(int(4*cc[0,k])+1)*(int(nh[1])+4)
            hh.append(dict(classes=[int(cc[0,k]),int(cc[1,k])],d=d,vote=int(d>0)))
        state.append(dict(code=k,sign=k//8,trans=k%8,train=a[:,k].tolist(),d=v,model=int(models[43][k]),last=int(models[0][k//8]),halves=hh))
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        ty,tx=split(lo,hi);assert len(ty)==1335
        raw0=models[0][tx[:,0]].astype(int);raw1=models[43][tx[:,43]].astype(int)
        data=counts(ty,tx,models);assert sum(sum(z["repair"])+sum(z["damage"]) for z in data)==int((raw0!=raw1).sum())
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=len(ty),raw_last_BA=ba(tx[:,0]==ty,ty),fitted_last_BA=ba(raw0==ty,ty),trans_BA=ba(raw1==ty,ty),raw_last_differences=int((raw0!=tx[:,0]).sum()),states=data))
    return dict(train=len(y),cal=len(cy),prefix=prefix,hashes=HASHES,state=state,calStates=counts(cy,cx,models),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
