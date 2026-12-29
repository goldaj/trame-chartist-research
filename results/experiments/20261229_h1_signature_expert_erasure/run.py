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
















NAMES=["LAST","COUNT","VOTE","FIXED","REGRET24","REGRET168","REGRET-CAL","REGRET-RETARD","REGRET-UNWEIGHTED"]
SIZES=[2,18,3,3,3,9,9,3,3,3,9,9]
def rank(v,a):return (sum(x<v for x in a)+.5*sum(x==v for x in a))/len(a)
def band(p):return min(2,math.floor(3*p))
def feature(z,i):
    a=[int(z[k][0]>z[k-1][0]) for k in range(i-7,i+1)]
    def f(j):
        c,h,l,o,v=z[j];past=z[j-16:j]
        # Integer cross products for range ranks; volume uses Decimal.
        rr=(sum((x[1]-x[2])*c<(h-l)*x[0] for x in past)+.5*sum((x[1]-x[2])*c==(h-l)*x[0] for x in past))/len(past)
        x=band(rr);y=band(rank(v,[u[4] for u in past]));s=band(.5 if h==l else (c-l)/(h-l))
        return x,y,s,3*x+y,3*x+s
    return (a[-1],9*a[-1]+sum(a),*f(i),*f(i-7))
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
            k=feature(z,i);assert all(0<=x<s for x,s in zip(k,SIZES))
            if i%31==0:assert k==feature(z[:i+1],i);fix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),*k))
    fixture=0
    z=[(100,100,100,100,1)]*130
    assert feature(z,128)==(0,0,1,1,1,4,4,1,1,1,4,4);fixture+=1
    for v in [0,.3333333333333333,.5,.6666666666666666,1]:
        assert 0<=band(v)<=2;fixture+=1
    assert rank(0,[1,1])==0 and rank(1,[1,1])==.5 and rank(2,[1,1])==1;fixture+=3
    A=np.array(bases);T=A[:,0];Y=A[:,1];K=A[:,2:]
    tr=T<stamp(2018,7);unused=(T>=stamp(2018,7))&(T<stamp(2019,1))
    f=[fit(K[tr,j],Y[tr],k) for j,k in enumerate(SIZES)]
    P=np.stack([m[K[:,j]] for j,m in enumerate(f)]);D=np.vstack([P[:7],P[2:7].mean(axis=0),P[7:].mean(axis=0)])>.5
    # Frozen TRAIN experts; split later calibration strictly by dates.
    experts=D[:7].astype(int)
    a=(T>=stamp(2018,7))&(T<stamp(2018,10))
    b=(T>=stamp(2018,10))&(T<stamp(2019,1))
    base=experts[0]
    count=experts.sum(axis=0)
    sig=(experts*(1<<np.arange(7))[:,None]).sum(axis=0)
    coarse=8*base+count
    eligible=(count>0)&(count<7)
    weights=np.where(Y==1,.5/Y[tr].mean(),.5/(1-Y[tr].mean()))
    gain=np.where(base!=Y,1.,-1.)*weights
    def learn(key):
        raw=[];qualified=[];cells=[]
        for k in sorted(set(key[a&eligible])):
            aa=a&eligible&(key==k);bb=b&eligible&(key==k)
            ga=float(gain[aa].sum());gb=float(gain[bb].sum())
            if aa.sum()>=24 and ga>0:
                raw.append(int(k))
                if bb.sum()>=12 and gb>0:qualified.append(int(k))
            cells.append((int(aa.sum()),int(bb.sum()),ga>0,gb>0))
        return raw,qualified,cells
    re,qe,ce=learn(sig);rg,qg,cg=learn(coarse);_,qall,ca=learn(np.zeros(len(Y),int))
    rotated=sig.copy()
    # Destroy identities only at fixed LAST and vote count, within each CAL block.
    for block in (a,b):
        for k in np.unique(coarse[block]):
            ix=np.flatnonzero(block&(coarse==k))
            rotated[ix]=np.roll(sig[ix],1)
    assert np.all((rotated&1)==base)
    assert np.array_equal(np.array([int(x).bit_count() for x in rotated]),count)
    _,qr,cr=learn(rotated)
    def predict(key,table):
        return base ^ (eligible & np.isin(key,table)).astype(int)
    lag=np.r_[-1,sig[:-1]]
    lag[np.r_[True,np.diff(T)!=3600]]=-1
    masks=[127^(1<<j) for j in range(1,7)]
    for v in range(128):
        for j,m in enumerate(masks,1):
            assert (v&m)==((v^(1<<j))&m)
            assert all((v&m)!=((v^(1<<k))&m) for k in range(7) if k!=j)
            fixture+=1
    proj=[learn(sig&m)[1] for m in masks]
    rotproj=[learn(rotated&m)[1] for m in masks]
    real=np.stack([eligible & np.isin(sig&m,t) for m,t in zip(masks,proj)]).sum(axis=0)
    rot=np.stack([eligible & np.isin(sig&m,t) for m,t in zip(masks,rotproj)]).sum(axis=0)
    exact=predict(sig,qe)
    allD=np.stack([base,exact,predict(coarse,qg),predict(np.zeros(len(Y),int),qall),predict(lag,qe),base^(real>=1),base^(real==6),base^(real>=4),base^((real==6)&(exact!=base)),base^(rot==6),base^(rot>=4)])
    names=['LAST','EXACT','COARSE','GLOBAL','LAG','ANY','ALL','MAJ','EXACT-ALL','ROT-ALL','ROT-MAJ']
    assert np.all((real==6)<=(real>=4)) and np.all((real>=4)<=(real>=1))
    assert np.all((allD[8]!=base)<=((allD[6]!=base)&(exact!=base)))
    assert np.all(allD[:,~eligible]==base[~eligible])
    for t in range(1,len(Y),127):
        expect=sig[t-1] if T[t]-T[t-1]==3600 else -1
        assert lag[t]==expect
        assert allD[1,t]==(base[t]^int(eligible[t] and sig[t] in qe))
        fixture+=2
    # Synthetic fixture: same count and LAST, different expert identities.
    assert 0b0010110.bit_count()==0b0100110.bit_count() and (0b0010110&1)==(0b0100110&1);fixture+=1
    output=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);y=Y[te];d=allD[:,te];n=len(y);ok=(d==y[None,:]).astype(int)
        rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        results=[]
        for j,name in enumerate(names):
            def cmp(b):
                diff=ok[j]-ok[b];yy=y[ix];dd=diff[ix];cnt0=(yy==0).sum(axis=1);cnt1=(yy==1).sum(axis=1)
                vals=.5*((dd*(yy==0)).sum(axis=1)/cnt0+(dd*(yy==1)).sum(axis=1)/cnt1)
                return dict(delta=float(ba(diff,y)),lower=float(np.sort(vals)[int(.05*len(vals))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
            results.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsEXACT=cmp(1),vsCOARSE=cmp(2),vsROTALL=cmp(9),vsROTMAJ=cmp(10),flips=int((d[j]!=d[0]).sum()),flipsExact=int((d[j]!=d[1]).sum())))
        correct=base[te]==y
        free=eligible[te];selected=(real[te]==6);majority=(real[te]>=4)
        output.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=results,eligible=int(free.sum()),oracleAll=float(ba(correct|selected,y)),oracleMaj=float(ba(correct|majority,y)),supportHistogram=[int((real[te]==i).sum()) for i in range(7)],rotHistogram=[int((rot[te]==i).sum()) for i in range(7)]))
    return dict(prefix=fix,fixtures=fixture,hashes=HASHES,train=int(tr.sum()),calA=int(a.sum()),calB=int(b.sum()),cells=dict(exact=len(ce),coarse=len(cg),exactRaw=len(re),exactQualified=len(qe),coarseRaw=len(rg),coarseQualified=len(qg),globalQualified=len(qall),rotQualified=len(qr)),rotChanges=[int(((rotated!=sig)&block).sum()) for block in (a,b)],projectionCells=[len(t) for t in proj],rotProjectionCells=[len(t) for t in rotproj],windows=output)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
