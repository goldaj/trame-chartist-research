"""Causal paired block gate for monthly frozen H1 decoders."""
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
















NAMES=["LAST","COUNT","LAST-REL","LAST-INVERSION","LAST-RESET-REL","LAST-LOCAL-AGE","LAST-JOINT-AGE","LAST-REL-ROT","LAST-REL-LAG","LAST-INVERSION-ROT"]
SIZES=[2,18,18,8,18,18,18,18,18,8]
from itertools import product
def rank(v,a):return (sum(x<v for x in a)+.5*sum(x==v for x in a))/len(a)
def band(p):return min(2,math.floor(3*p))
def sgn(x):return int(x>0)-int(x<0)
def word(z,i):
    a=[]
    for j in range(i-8,i+1):
        c,h,l,o,v=z[j];past=z[j-16:j]
        rr=(sum((x[1]-x[2])*c<(h-l)*x[0] for x in past)+.5*sum((x[1]-x[2])*c==(h-l)*x[0] for x in past))/len(past)
        a.append((band(rr),band(rank(v,[u[4] for u in past]))))
    return tuple(tuple((min(x,y),max(x,y)) for x,y in zip(a[k],a[k+1])) for k in range(8))
def mem(w,joint):
    s=list(w[0]);ages=[1,1];cuts=[0,0]
    for v in w[1:]:
        q=[(max(x[0],y[0]),min(x[1],y[1])) for x,y in zip(s,v)];bad=[x>y for x,y in q]
        for j in range(2):
            if bad[j] or (joint and any(bad)):
                s[j]=v[j];ages[j]=1;cuts[j]+=1
            else:s[j]=q[j];ages[j]+=1
    assert all(x<=y for x,y in s)
    return ages,cuts
def rel(a,b):return 3*(sgn(a[0]-b[0])+1)+sgn(a[1]-b[1])+1
def inv(a,b):return 2*int(a[0]<b[0])+int(a[1]<b[1])
def age(a):return sum((3 if i==0 else 1)*(0 if x==1 else 1 if x<=3 else 2) for i,x in enumerate(a))
def feature(z,i):
    a=[int(z[k][0]>z[k-1][0]) for k in range(i-7,i+1)];last=a[-1]
    w=word(z,i);l,lc=mem(w,False);j,jc=mem(w,True)
    rw=tuple((x[0],w[(k+1)%8][1]) for k,x in enumerate(w));rl,_=mem(rw,False);rj,_=mem(rw,True)
    lw=word(z,i-7);ll,_=mem(lw,False);lj,_=mem(lw,True)
    v=inv(l,j);rv=inv(rl,rj)
    return (last,9*last+sum(a),9*last+rel(l,j),4*last+v,9*last+rel(lc,jc),9*last+age(l),9*last+age(j),9*last+rel(rl,rj),9*last+rel(ll,lj),4*last+rv),v,rv
def check():
    ints=[(a,b) for a in range(3) for b in range(a,3)];n=0
    for a,b,c,d in product(ints,repeat=4):
        l,_=mem(((a,b),(c,d)),False);j,_=mem(((a,b),(c,d)),True)
        assert all(x>=y for x,y in zip(l,j));n+=1
    w=(((0,0),(0,0)),((2,2),(0,1)),((2,2),(1,1)))
    l,_=mem(w,False);j,_=mem(w,True);assert l[1]==1 and j[1]==2 and inv(l,j)==1
    return n+1
def fit(x,y,k):
    counts=np.array([np.bincount(x[y==q],minlength=k) for q in (0,1)])
    f=counts+4/k;f/=f.sum(axis=1)[:,None];return f[1]/f.sum(axis=0)
def ba(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    fix=0;bases=[]
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            k,v,rv=feature(z,i);assert all(0<=x<s for x,s in zip(k,SIZES))
            if i%31==0:assert (k,v,rv)==feature(z[:i+1],i);fix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),v,rv,*k))
    fixture=check()
    A=np.array(bases);T=A[:,0];Y=A[:,1];V=A[:,2];RV=A[:,3];K=A[:,4:]
    tr=T<stamp(2018,7);unused=(T>=stamp(2018,7))&(T<stamp(2019,1))
    f=[fit(K[tr,j],Y[tr],k) for j,k in enumerate(SIZES)]
    P=np.stack([m[K[:,j]] for j,m in enumerate(f)]);D=P>.5
    output=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);y=Y[te];d=D[:,te];n=len(y);day=T[te]//86400;ok=(d==y[None,:]).astype(int)
        rng=np.random.default_rng(20261229+k);ix=np.concatenate([(rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n],axis=1).reshape(1000,-1)[:,:n]
        results=[]
        for j,name in enumerate(NAMES):
            def cmp(b):
                diff=ok[j]-ok[b];yy=y[ix];dd=diff[ix];cnt0=(yy==0).sum(axis=1);cnt1=(yy==1).sum(axis=1)
                vals=.5*((dd*(yy==0)).sum(axis=1)/cnt0+(dd*(yy==1)).sum(axis=1)/cnt1)
                return dict(delta=float(ba(diff,y)),lower=float(np.sort(vals)[int(.05*len(vals))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
            results.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsCOUNT=cmp(1),vsLOCAL=cmp(5),vsJOINT=cmp(6),vsROT=cmp(7),vsLAG=cmp(8),vsINVROT=cmp(9),flips=int((d[j]!=d[0]).sum())))
        base=ok[0].astype(bool);v=V[te];rv=RV[te]
        output.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=results,inversion=int((v>0).sum()),rotation=int((rv>0).sum()),maskDiff=int((v!=rv).sum()),invFlips=int(((v>0)&(d[3]!=d[0])).sum()),oracle=float(ba(base|(v>0),y)),oracleRot=float(ba(base|(rv>0),y))))
    return dict(prefix=fix,fixtures=fixture,hashes=HASHES,train=int(tr.sum()),unused=int(unused.sum()),windows=output)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
