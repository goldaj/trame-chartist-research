"""H1: matched feature scale control, same six coefficients, same labels."""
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




















NAMES=["LAST","COUNT8","SIGNED","ABS","JOINT","PERM-JOINT","LINEAR-LAST","RAW4","CROSS4","SCALAR","PERM-SCALAR","RAW-SMALL","FLOOR","FLOOR-SMALL","STD","STD-SMALL"]
KEYS=[2,18,8,8,50,50]
def ba(ok,y):return float(.5*(ok[y==0].mean()+ok[y==1].mean()))
def sg(x):return int(x>0)-int(x<0)
def ret(rs,j):
    d=rs[j][0]-rs[j-1][0];a=abs(d)*10**6;b=rs[j-1][0]
    return sg(d)*max(int(d!=0),(2*a+b)//(2*b))
def tau(x,y):return sum(sg(x[j]-x[i])*sg(y[j]-y[i]) for i in range(len(x)) for j in range(i+1,len(x)))
def bin4(z):return 0 if z<=-8 else 1 if z<0 else 2 if z<8 else 3
def rel(a,b):
    u=sg(b[1]-a[1]);l=sg(b[2]-a[2])
    if u>=0 and l>=0 and (u or l):return 1
    if u<=0 and l<=0 and (u or l):return 2
    if u>0 and l<0:return 3
    if u<0 and l>0:return 4
    return 0
R=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
def perm(z):return (7*z+3)%25
def features(rs,i):
    r=[ret(rs,j) for j in range(i-7,i+1)];v=[rs[j][4] for j in range(i-7,i+1)]
    s=int(r[-1]>0);n=sum(x>0 for x in r);a,b=rel(rs[i-2],rs[i-1]),rel(rs[i-1],rs[i]);z=5*a+b
    return (s,9*s+n,4*s+bin4(tau(r,v)),4*s+bin4(tau(list(map(abs,r)),v)),25*s+z,25*s+perm(z))
def vec(f,j):
    s=2*f[0]-1;z=f[4]%25;a,b=R[z//5];c,d=R[z%5]
    if j>=11:
        scale=.01 if j in (11,13,15) else 1.
        return [1,s,a*scale,b*scale,c*scale,d*scale]
    return {6:[1,s],7:[1,s,a,b,c,d],8:[1,s,a,b,c,a*d-b*c],9:[1,s,(z-12)/12],10:[1,s,(perm(z)-12)/12]}[j]
def fixture():
    legal=[(0,h,l,0) for l in range(-2,3) for h in range(l,3)]
    for a in legal:
      for b in legal:
        r=rel(a,b);assert rel(b,a)==[0,2,1,4,3][r];assert rel(tuple(3*x+7 for x in a),tuple(3*x+7 for x in b))==r
    assert len({perm(i) for i in range(25)})==25
    return len(legal)**2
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
            f=features(z,i);assert all(0<=v<k for v,k in zip(f,KEYS))
            if i%31==0:assert f==features(z[:i+1],i);prefix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),f))
    def split(lo,hi):
        b=[z for z in bases if lo<=z[0]<hi];return np.array([z[1] for z in b]),np.array([z[2] for z in b])
    y,x=split(0,stamp(2018,7));cy,cx=split(stamp(2018,7),stamp(2019,1));assert len(y)==4215 and len(cy)==4416
    def fit(y,x,j,k):
        c=np.stack([np.bincount(x[y==b,j],minlength=k) for b in (0,1)]);n=np.bincount(y,minlength=2);assert np.all(c.sum(axis=1)==n)
        p=(c+4/k)/(n[:,None]+4)
        return (p[1]>p[0]).astype(int),np.min(c,axis=0)>=5
    models=[fit(y,x,j,k) for j,k in enumerate(KEYS)];cm=[fit(cy,cx,j,k) for j,k in enumerate(KEYS)]
    weights=1/(2*np.bincount(y)[y]);ls=[];scalers={}
    for j in range(6,16):
        X=np.array([vec(f,j) for f in x],float)
        if j>=12:
            mu=X[:,2:].mean(axis=0);sd=X[:,2:].std(axis=0);sd=np.maximum(sd,1.) if j in (12,13) else np.where(sd>0,sd,1.)
            scalers[j]=(mu,sd);X[:,2:]=(X[:,2:]-mu)/sd
        b=np.zeros(X.shape[1])
        for _ in range(100):
            p=1/(1+np.exp(-(X@b)));g=X.T@((p-y)*weights);g[1:]+=.02*b[1:];b-=.2*g
        ls.append(b)
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        ty,tx=split(lo,hi);assert len(ty)==1335
        raw=[v[tx[:,j]] for j,(v,s) in enumerate(models)];base=raw[0].copy()
        for j in range(2,len(models)):raw[j]=np.where(models[j][1][tx[:,j]],raw[j],base)
        assert np.array_equal(raw[4],raw[5])
        probs=[]
        for j,b in enumerate(ls,6):
            X=np.array([vec(f,j) for f in tx],float)
            if j in scalers:
                mu,sd=scalers[j];X[:,2:]=(X[:,2:]-mu)/sd
            p=1/(1+np.exp(-(X@b)));probs.append(p);raw.append((p>.5).astype(int))
        assert np.allclose(probs[8],probs[9],atol=1e-10,rtol=0) and np.array_equal(raw[14],raw[15])
        n=len(ty);rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
        def lower(diff):
            dd=diff[ix];vals=.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1);return float(np.sort(vals)[50])
        def cmp(a,b):
            diff=(a==ty).astype(int)-(b==ty).astype(int)
            return dict(delta=ba(diff,ty),lower=lower(diff),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()),byClass=[dict(R=int(((diff==1)&(ty==j)).sum()),D=int(((diff==-1)&(ty==j)).sum())) for j in (0,1)])
        scores=[]
        for j,name in enumerate(NAMES):
            v=raw[j];m=dict(name=name,ba=ba(v==ty,ty))
            if j>=2:m.update(absoluteLower=lower((v==ty).astype(int)),vsLAST=cmp(v,base),vsCOUNT=cmp(v,raw[1]))
            if j in (4,5):
                z=tx[:,j];size=KEYS[j];r0=np.bincount(z[ty==0],minlength=size)/(2*(ty==0).sum());r1=np.bincount(z[ty==1],minlength=size)/(2*(ty==1).sum())
                cap=np.maximum(r0,r1);dual=models[j][1]&cm[j][1];fallback=(base==ty)&~dual[z]
                m.update(covered=int(models[j][1][z].sum()),dual=int(dual[z].sum()),oracleDual=float(cap[dual].sum()+ba(fallback,ty)))
            if j>=6:m.update(brier=ba((probs[j-6]-ty)**2,ty),vsLinearLAST=cmp(v,raw[6]))
            if j==8 or j>=11:m["vsRAW4"]=cmp(v,raw[7])
            if j==10:m["vsSCALAR"]=cmp(v,raw[9])
            scores.append(m)
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,distinctJoint=len(set(tx[:,4]%25)),results=scores))
    return dict(train=len(y),cal=len(cy),geometry=fixture(),prefix=prefix,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
