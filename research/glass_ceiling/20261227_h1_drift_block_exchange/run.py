"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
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
            rows[t]=c
    return rows
def decomp(a,b,d):
    ua,ra=a;ub,rb=b
    common=(ua>0)&(ub>0);outside=~common
    compose=float(np.sum(((ub-ua)*(ra+rb)*d/4)[common]))
    assoc=float(np.sum(((ua+ub)*(rb-ra)*d/4)[common]))
    unmatched=float(np.sum(((ub*rb-ua*ra)*d/2)[outside]))
    delta=float(np.sum((ub*rb-ua*ra)*d/2))
    assert abs(compose+assoc+unmatched-delta)<1e-12
    return dict(compose=compose,assoc=assoc,unmatched=unmatched,delta=delta,massA=float(ua[outside].sum()),massB=float(ub[outside].sum()),shared=int(common.sum()),discordantShared=int((common&(d!=0)).sum()),discordant=int((d!=0).sum()))
def D(u,r):return np.array(u,float),np.array(r,float)
fx=[.25]*4;rx=[.5,-.5,.5,-.5];dd=np.array([2,0,-2,0]);a=D(fx,rx);b=D([.4,.4,.1,.1],rx);c=D(fx,[-x for x in rx]);e=D([.5,.5,0,0],rx);f=D([0,0,.5,.5],rx)
assert abs(decomp(a,b,dd)["assoc"])<1e-12 and abs(decomp(a,c,dd)["compose"])<1e-12 and decomp(e,f,dd)["shared"]==0 and decomp(a,a,dd)["delta"]==0
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)];examples=[]
    for b,e in zip(edges[:-1],edges[1:]):
        c=[rows[t] for t in ts[b:e]];s=[int(x>y) for x,y in zip(c[1:],c[:-1])]
        for t in range(7,len(s)-1):
            w=s[t-7:t+1];key=[w[-1],sum(w),sum(x*(2**j) for j,x in enumerate(reversed(w)))];examples.append((ts[b+t+2],s[t+1],key))
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    T=np.array([x[0] for x in examples]);Y=np.array([x[1] for x in examples]);K=np.array([x[2] for x in examples]);tr=T<stamp(2018,7)
    names=["LAST","BAG","WORD"];sizes=[2,9,256];models=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(K[tr&(Y==a),j],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True);models.append(2*(f[1]>f[0]).astype(int)-1)
    periods=[]
    for lo,hi,name in [(stamp(2018,7),stamp(2018,10),"2018Q3"),(stamp(2018,10),stamp(2019,1),"2018Q4"),(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]:
        mask=(T>=lo)&(T<hi);assert np.all(np.diff(T[mask])==3600);periods.append((name,Y[mask],K[mask]))
    outputs=[]
    for width in (24,168):
        for index,(ia,ib) in enumerate(((0,2),(1,3))):
            na=len(periods[ia][1])//width;nb=len(periods[ib][1])//width;N=na+nb;rng=np.random.default_rng(20261227+width+index)
            perms=np.stack([rng.permutation(N) for _ in range(1000)])
            for j in (1,2):
                size=18 if j==1 else 256;z=np.arange(size);d=(models[1][z%9]-models[0][z//9]) if j==1 else (models[2][z]-models[0][z%2])
                cnt=[]
                for i,n in ((ia,na),(ib,nb)):
                    _,y,keys=periods[i];x=9*keys[:,0]+keys[:,1] if j==1 else keys[:,2]
                    for b in range(n):
                        yy=y[b*width:(b+1)*width];xx=x[b*width:(b+1)*width]
                        cnt.append(np.stack([np.bincount(xx[yy==a],minlength=size) for a in (0,1)]))
                cnt=np.stack(cnt);assert cnt.shape==(N,2,size) and np.all(cnt.sum(axis=(1,2))==width);total=cnt.sum(axis=0)
                def dist(c):
                    p=c/c.sum(axis=1,keepdims=True);m=p[0]+p[1];return m/2,np.divide(p[1]-p[0],m,out=np.zeros(size),where=m>0)
                a=cnt[:na].sum(axis=0);observed=decomp(dist(a),dist(total-a),d)
                sims=[]
                for q in perms:
                    a=cnt[q[:na]].sum(axis=0);sims.append(decomp(dist(a),dist(total-a),d))
                result={}
                for field in ("assoc","compose","delta"):
                    v=np.sort(np.abs([x[field] for x in sims]));ob=observed[field];result[field]=dict(observed=ob,p95=float(v[949]),p=float((1+(v>=abs(ob)-1e-14).sum())/1001))
                outputs.append(dict(width=width,name=names[j],fromWindow=periods[ia][0],toWindow=periods[ib][0],na=na,nb=nb,removedA=len(periods[ia][1])-na*width,removedB=len(periods[ib][1])-nb*width,observed=observed,result=result))
    return dict(fixtures="PASS",hashes=HASHES,train=int(tr.sum()),permutationsPerContrast=1000,outputs=outputs)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

