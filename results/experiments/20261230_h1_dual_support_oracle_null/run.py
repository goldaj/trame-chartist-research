"""Native H1 renewal of the three greatest absolute returns, fixed causal window."""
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
NAMES=["LAST","COUNT8","ABS-FLUX","SIGNED-FLUX","ABS-PAIR","SIGNED-PAIR","JOINT","ROT-FLUX","LAG7-FLUX","REV-FLUX","END-AMP","MID-AMP","SIGNED-AMP","FLUX-AMPMAG","AMP-PAIR","ROT-AMP","LAG-AMP","REV-AMP"]
KEYS=[2,18,10,10,18,18,18,10,10,10,10,10,10,18,18,10,10,10]
def ba(ok,y):return float(.5*(ok[y==0].mean()+ok[y==1].mean()))
def sg(x):return int(x>0)-int(x<0)
def flux(v,absolute=False):
    assert len(v)==9
    w=list(map(abs,v)) if absolute else v
    def rk(x):return sum(2*int(y<x)+int(y==x) for y in w[1:-1])
    old,new=rk(w[0]),rk(w[-1]);d=new-old
    def concord(w):return sum(sg(b-a) for i,a in enumerate(w) for b in w[i+1:])
    assert concord(w[1:])-concord(w[:-1])==new+old-14
    def b(x):return 0 if x<-4 else 1 if x<0 else 2 if x==0 else 3 if x<=4 else 4
    def q(x):return 0 if x<5 else 2 if x>9 else 1
    return b(d),3*q(old)+q(new),d,old,new
def ret(rs,j):
    d=rs[j][0]-rs[j-1][0];q=Fraction(abs(d)*10**6,rs[j-1][0])
    return sg(d)*max(int(d!=0),(2*q.numerator+q.denominator)//(2*q.denominator))
def amp(v):
    a,b=abs(v[0]),abs(v[8]);d=b-a;z=a+b;m=sum(map(abs,v[1:8]));s=v[8]-v[0]
    def code(d,z):return 2 if not d else (0 if -3*d>z else 1) if d<0 else (4 if 3*d>z else 3)
    return code(d,z),code(d,m+z),code(s,z),min(2,3*abs(d)//z) if z else 0,sg(d)+1
def features(rs,i):
    v=[ret(rs,j) for j in range(i-8,i+1)];s=int(v[-1]>0);n=sum(x>0 for x in v[1:])
    a,b=flux(v,True),flux(v);rot=flux(v[1:]+v[:1],True);lag=flux([ret(rs,j) for j in range(i-15,i-6)],True);rev=flux(v[::-1],True)
    u=amp(v);ar=amp(v[1:]+v[:1]);al=amp([ret(rs,j) for j in range(i-15,i-6)]);av=amp(v[::-1])
    return s,9*s+n,5*s+a[0],5*s+b[0],9*s+a[1],9*s+b[1],9*s+3*(sg(a[2])+1)+sg(b[2])+1,5*s+rot[0],5*s+lag[0],5*s+rev[0],5*s+u[0],5*s+u[1],5*s+u[2],9*s+3*(sg(a[2])+1)+u[3],9*s+3*(sg(a[2])+1)+u[4],5*s+ar[0],5*s+al[0],5*s+av[0]
def fixture():
    assert flux([1,2,2,2,2,2,2,2,3],True)[2]==flux([1,2,2,2,2,2,2,2,100],True)[2] and amp([1,2,2,2,2,2,2,2,3])[3]!=amp([1,2,2,2,2,2,2,2,100])[3]
    n=0;changed=0;disagree=0
    for v0 in product((-1,0,1),repeat=9):
        v=list(v0);a,b,c,r=flux(v,True),flux(v),flux([-x for x in v]),flux(v[::-1],True)
        assert a==flux([7*x for x in v],True)==flux([-x for x in v],True)
        assert b==flux([7*x for x in v]) and c[2]==-b[2] and c[3]==14-b[3]
        assert r[2]==-a[2] and r[3]==a[4] and r[4]==a[3]
        u,ur,um=amp(v),amp(v[::-1]),amp([-x for x in v])
        assert u==amp([7*x for x in v])
        assert list(ur[:3])==[4-x for x in u[:3]] and ur[3]==u[3] and ur[4]==2-u[4]
        assert um[:2]==u[:2] and um[2]==4-u[2] and um[3:]==u[3:]
        disagree+=int(a[0]!=b[0]);changed+=int(a[2]!=0);n+=1
    return dict(n=n,changed=changed,disagree=disagree)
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
                m.update(absoluteLower=lower((v==ty).astype(int)),vsLAST=cmp(v,base),vsCOUNT=cmp(v,raw[1]),vsABS=cmp(v,raw[2]),vsSIGNED=cmp(v,raw[3]),vsROT=cmp(v,raw[7]),vsLAG=cmp(v,raw[8]),vsREV=cmp(v,raw[9]),covered=int(models[j][1][z].sum()),dual=int(dual[z].sum()),oracle=float(cap.sum()),oracleDual=float(cap[dual].sum()+ba(fallback,ty)),fluxDiff=int((tx[:,2]!=tx[:,3]).sum()),fluxNonzero=int((tx[:,2]%5!=2).sum()),fluxBins=[int((tx[:,2]%5==u).sum()) for u in range(5)],vsEnd=cmp(v,raw[10]),vsAmpRot=cmp(v,raw[15]),vsAmpLag=cmp(v,raw[16]),vsAmpRev=cmp(v,raw[17]),ampRankDiff=int((tx[:,10]!=tx[:,2]).sum()),ampMidDiff=int((tx[:,10]!=tx[:,11]).sum()),ampBins=[int((tx[:,10]%5==u).sum()) for u in range(5)])
                assert m["oracleDual"]<=m["oracle"]+1e-12
                if name in ("END-AMP","MID-AMP","FLUX-AMPMAG","AMP-PAIR"):
                    sp=dual[z];a0=int((ty==0).sum());a1=n-a0
                    groups=[np.flatnonzero((base==v0)&(sp==v1)) for v0 in (0,1) for v1 in (False,True)]
                    def matched_cap(labels):
                        assert int((labels==0).sum())==a0
                        c0=np.bincount(z[labels==0],minlength=size)/(2*a0)
                        c1=np.bincount(z[labels==1],minlength=size)/(2*a1)
                        assert abs(ba(base==labels,labels)-ba(base==ty,ty))<1e-12
                        return float(np.maximum(c0,c1)[dual].sum()+ba((base==labels)&~sp,labels))
                    actual=matched_cap(ty);assert abs(actual-m["oracleDual"])<1e-12
                    rrng=np.random.default_rng(20261230+100*k+j);null=[]
                    for q in range(199):
                        labels=ty.copy()
                        for ids in groups:
                            if len(ids)>1:labels[ids]=np.roll(ty[ids],int(rrng.integers(1,len(ids))))
                            assert np.array_equal(np.bincount(labels[ids],minlength=2),np.bincount(ty[ids],minlength=2))
                        null.append(matched_cap(labels))
                    m["matchedOracleNull"]={"strataSizes":[len(g) for g in groups],"actual":actual,"median":float(np.median(null)),"q95":float(np.sort(null)[189]),"max":max(null),"geActual":int(sum(v>=actual-1e-12 for v in null)),"ge60":int(sum(v>=.60 for v in null)),"n":len(null)}
            scores.append(m)
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=scores))
    return dict(train=len(y),cal=len(cy),fixtures=fixture(),prefix=prefix,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
