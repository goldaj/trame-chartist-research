"""H1 causal disagreement evidence transfer."""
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
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]),v)
    return rows













from collections import deque
NAMES=["LAST","COUNT8","CLOSELOCATION","ROLL90-PAIR","CUSUM3-COUNT","CUSUM10-COUNT","CUSUM3-CLOSE","CUSUM10-CLOSE","CUSUM3-BOTH","CUSUM10-BOTH","CUSUM10-BOTH-D1"]
SIZES=[2,18,6]
CONFIGS=[("ROLL",10,0),("COUNT",3,0),("COUNT",10,0),("CLOSE",3,0),("CLOSE",10,0),("BOTH",3,0),("BOTH",10,0),("BOTH",10,1)]
def feature(z,i):
    c,h,l=z[i][:3];s=int(c>z[i-1][0]);n=sum(int(z[k][0]>z[k-1][0]) for k in range(i-7,i+1));cl=min(2,(3*(c-l))//(h-l)) if h>l else 1
    return [s,9*s+n,3*s+cl]
def route(history,test,kind,threshold=10,delay=0):
    q=[0.,0.];active=[False,False];prev=deque();queue=deque();out=[];ac=sw=last=0
    candidates=[1] if kind=="COUNT" else [2] if kind=="CLOSE" else [1,2]
    def observe(z):
        y,bits=z
        if kind=="ROLL":
            prev.append(z)
            if len(prev)>90:prev.popleft()
            return
        for j in candidates:
            if bits[j]==bits[0]:continue
            q[j-1]=max(0.,q[j-1]+math.log(1.2 if bits[j]==y else .8))
            if q[j-1]>=math.log(threshold):active[j-1]=True
            if q[j-1]==0:active[j-1]=False
    def ingest(z):
        queue.append(z)
        if len(queue)>delay:observe(queue.popleft())
    for z in history:ingest(z)
    for z in test:
        y,bits=z;choice=0
        if kind=="ROLL":
            score=[sum(int(b[j]==a) for a,b in prev) for j in range(3)]
            choice=score.index(max(score))
        else:
            for j in candidates:
                if active[j-1] and (choice==0 or q[j-1]>q[choice-1]):choice=j
        out.append(bits[choice]);ac+=choice!=0;sw+=choice!=last;last=choice;ingest(z)
    return dict(out=np.array(out),activation=ac,switches=sw)
def fixtures():
    toy=lambda y:(y,[0,1,1]);eq=(1,[1,1,1]);ncheck=0
    for t in (3,10):
        n=math.ceil(math.log(t)/math.log(1.2));train=[toy(1)]*(n-1);test=[toy(1)]*2
        a=route(train,test,"COUNT",t)["out"];assert a.tolist()==[0,1]
        assert route(train+[eq]*20,test,"COUNT",t)["out"][0]==0
        assert route(train,test,"COUNT",t,1)["out"][1]==0
        r=route([toy(1)]*n,[toy(0)]*30,"COUNT",t)["out"];assert r[0]==1 and r[-1]==0
        ncheck+=5
    return ncheck
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    bases=[];fix=0
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(20,len(seg)-1):
            k=feature(z,i);assert all(0<=v<m for v,m in zip(k,SIZES))
            if i%31==0:assert k==feature(z[:i+1],i);fix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),*k))
    A=np.array(bases);T=A[:,0].astype(np.int64);Y=A[:,1].astype(int);K=A[:,2:].astype(int)
    tr=T<stamp(2018,7);R=(T>=stamp(2018,7))&(T<stamp(2019,1));probs=[]
    for j,size in enumerate(SIZES):
        counts=np.array([np.bincount(K[tr&(Y==q),j],minlength=size) for q in (0,1)])
        f=counts+4/size;f/=f.sum(axis=1)[:,None];probs.append(f[1]/f.sum(axis=0))
    B=(np.column_stack([p[K[:,j]] for j,p in enumerate(probs)])>.5).astype(int)
    history=[(int(y),b.tolist()) for y,b in zip(Y[R],B[R])];out=[];invariance=0
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);z=Y[te];d=B[te];n=len(z);cases=[(int(y),b.tolist()) for y,b in zip(z,d)]
        allD=[dict(out=d[:,j],activation=(n if j else 0),switches=0) for j in range(3)]
        for config in CONFIGS:
            a=route(history,cases,*config);allD.append(a)
            for i in (0,n//2,n-1):
                alt=cases.copy();alt[i]=(1-alt[i][0],alt[i][1]);assert np.array_equal(a["out"][:i+1],route(history,alt,*config)["out"][:i+1]);invariance+=1
        rng=np.random.default_rng(20261229+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def delta(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,classes=np.bincount(z,minlength=2).tolist(),results=[dict(name=name,ba=BA(a["out"]==z),activation=int(a["activation"]),switches=int(a["switches"]),vsLAST=delta(a["out"],allD[0]["out"]),vsCOUNT=delta(a["out"],allD[1]["out"]),vsCLOSE=delta(a["out"],allD[2]["out"]),vsROLL=delta(a["out"],allD[3]["out"])) for name,a in zip(NAMES,allD)]))
    return dict(fixtures=fix,synthetic=fixtures(),invariance=invariance,hashes=HASHES,baseTrain=int(tr.sum()),routerTrain=int(R.sum()),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
