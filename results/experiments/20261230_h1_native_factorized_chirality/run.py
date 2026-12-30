"""Native H1 ordinal triplet transport and conditional factorization."""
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




















from itertools import product
from fractions import Fraction
NAMES=["LAST","COUNT8","PARITY","MID","MONO","COUPLE","JOINT","PARITY-ROT","PARITY-REV","PARITY-LAG7"]
KEYS=[2,18,8,8,8,8,32,8,8,8]
def ba(ok,y):return float(.5*(ok[y==0].mean()+ok[y==1].mean()))
def sg(x):return int(x>0)-int(x<0)
def shape(v):
    p=m=o=c=n=0
    for a,b,z in zip(v,v[1:],v[2:]):
        ab,az,bz=sg(b-a),sg(z-a),sg(z-b);q=ab*az*bz
        if not q:continue
        n+=1;p+=q;m+=ab if ab==-bz else 0;o+=ab if ab==bz else 0;c+=q*sg(z)
    return (1+sg(p),1+sg(m),1+sg(o),1+sg(c)) if n else (3,3,3,3)
def ret(rs,j):
    diff=rs[j][0]-rs[j-1][0];a=Fraction(abs(diff)*10**6,rs[j-1][0])
    return sg(diff)*max(int(diff!=0),(2*a.numerator+a.denominator)//(2*a.denominator))
def features(rs,i):
    v=[ret(rs,j) for j in range(i-7,i+1)];s=int(rs[i][0]>rs[i-1][0]);n=sum(x>0 for x in v)
    assert (v[-1]>0)==bool(s)
    a=shape(v);b=shape(v[1:]+v[:1]);c=shape(v[::-1]);d=shape([ret(rs,j) for j in range(i-14,i-6)])
    return (s,9*s+n,4*s+a[0],4*s+a[1],4*s+a[2],4*s+a[3],16*s+4*a[0]+a[1],4*s+b[0],4*s+c[0],4*s+d[0])
def fixture():
    n=0
    for v in product(range(-2,3),repeat=7):
        a,b,c=shape(v),shape(v[::-1]),shape([3*x+4 for x in v])
        inv=lambda k:3 if k==3 else 2-k
        assert a[:3]==c[:3] and b[:3]==(inv(a[0]),a[1],inv(a[2]))
        tri=[]
        for t in range(2,len(v)):
            z=v[t-2:t+1]
            if len(set(z))!=3:continue
            p=(-1)**sum(z[u]>z[w] for u in range(3) for w in range(u+1,3))
            mid=int(z[1]==max(z))-int(z[1]==min(z))
            mono=int(z[0]<z[1]<z[2])-int(z[0]>z[1]>z[2])
            tri.append((p,mid,mono,p*sg(z[2])))
        assert a==tuple(1+sg(sum(z[k] for z in tri)) for k in range(4)) if tri else a==(3,3,3,3)
        n+=1
    return n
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
                m.update(absoluteLower=lower((v==ty).astype(int)),vsLAST=cmp(v,base),vsCOUNT=cmp(v,raw[1]),vsPARITY=cmp(v,raw[2]),vsMID=cmp(v,raw[3]),vsMONO=cmp(v,raw[4]),vsCOUPLE=cmp(v,raw[5]),vsROT=cmp(v,raw[7]),vsREV=cmp(v,raw[8]),vsLAG=cmp(v,raw[9]),covered=int(models[j][1][z].sum()),dual=int(dual[z].sum()),oracle=float(cap.sum()),oracleDual=float(cap[dual].sum()+ba(fallback,ty)),codeDiffPARITY=int((z!=tx[:,2]).sum()))
                assert m["oracleDual"]<=m["oracle"]+1e-12
            scores.append(m)
        assert np.array_equal(raw[2],raw[8])
        counts=[np.stack([np.bincount(x[y==b,j],minlength=size) for b in (0,1)]) for j,size in enumerate(KEYS)]
        nY=counts[0].sum(axis=1)
        arms=[("SINGLE",[2],False),("ADD2",[2,3],False),("ADD3",[2,3,4],False),("ADD4",[2,3,4,5],False),("HALF2",[2,3],True),("ADD2-ROT",[7,3],False),("ADD2-REV",[8,3],False),("ADD2-LAG",[9,3],False)]
        def route(z,js,half):
            l=int(z[0]);n0,n1=map(int,counts[0][:,l]);a=(n1+2)*(int(nY[0])+4);b=(n0+2)*(int(nY[1])+4)
            log=math.log(a/b);u,v=(a*a,b*b) if half else (a,b);used=0
            for j in js:
                cell=int(z[j]);assert cell//4==l
                c0,c1=map(int,counts[j][:,cell])
                if min(c0,c1)<5:continue
                num,den=(2*c1+1)*(n0+2),(2*c0+1)*(n1+2)
                u*=num;v*=den;log+=math.log(num/den)*(.5 if half else 1);used+=1
            pred=int(u>v);assert abs(log)<1e-12 or pred==int(log>0)
            p=1/(1+math.exp(-log));assert 0<p<1
            return pred,used,p
        derived=[];vectors=[]
        for name,js,half in arms:
            z=[route(t,js,half) for t in tx]
            p=np.array([v[0] for v in z]);vectors.append(p);probs=np.array([v[2] for v in z]);nll= -ba(np.where(ty==1,np.log(probs),np.log1p(-probs)),ty)
            derived.append(dict(name=name,ba=ba(p==ty,ty),absoluteLower=lower((p==ty).astype(int)),balancedNLL=nll,anySupport=sum(v[1]>0 for v in z),allSupport=sum(v[1]==len(js) for v in z),vsLAST=cmp(p,raw[0]),vsCOUNT=cmp(p,raw[1]),vsPARITY=cmp(p,raw[2]),vsMID=cmp(p,raw[3]),vsJOINT=cmp(p,raw[6])))
        assert np.array_equal(vectors[0],raw[2]) and np.array_equal(vectors[1],vectors[6])
        for r,v in zip(derived,vectors):r["vsADD2"]=cmp(v,vectors[1])
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=scores,derived=derived))
    return dict(train=len(y),cal=len(cy),fixtures=fixture(),prefix=prefix,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

