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
            rows[t]=(c,hi,lo)
    return rows
def components(c,t):
    b=np.log(c[t-1:t+1]);a=b[:,1:].mean(axis=1);z=b[:,0]-a;da=a[1]-a[0];dz=z[1]-z[0];r=b[1,0]-b[0,0];assert abs(r-da-dz)<1e-12
    return da,dz
def features(c,t):
    da,dz=components(c,t);pa,pz=components(c,t-1);last=int(c[t,0]>c[t-1,0]);a=int(da>1e-12);z=int(dz>1e-12);cross=2*last+a;dom=int(abs(dz)>abs(da));lag=int(abs(pz)>abs(pa))
    return [last,a,z,cross,2*cross+dom,2*cross+lag],dom
import itertools
from collections import Counter
PERM={p:i for i,p in enumerate(itertools.permutations(range(4)))}
def states(c,t):
    r=np.log(np.asarray(c[t-3:t+1])/np.asarray(c[t-4:t]));s=(r>0).astype(int);b=int(np.dot(s,[8,4,2,1]));last=int(s[-1]);a=abs(r);p=PERM[tuple(np.argsort(a,kind="stable"))];q=PERM[tuple(np.argsort(a[::-1],kind="stable"))];peak=int(np.argmax(a))
    return last,b,last*24+p,last*4+peak,b*24+p,b*24+q
DEPTHS=[1,2,4,8]
def suffix(c,t):
    b=0
    for j in range(t-7,t+1):b=2*b+int(c[j]>c[j-1])
    return [b&((1<<k)-1) for k in DEPTHS]
def valid(ts,t):return t>=8 and t+1<len(ts) and ts[t+1]-ts[t-8]==9*3600
def new():return [(np.zeros(1<<d,dtype=int),np.zeros(1<<d,dtype=int)) for d in DEPTHS]
def update(model,s,y):
    for (n,k),i in zip(model,s):n[i]+=1;k[i]+=y
def estimates(model,s):
    vals=[(n[i],k[i]) for (n,k),i in zip(model,s)];n,k=vals[0];p=(k+1)/(n+2);l=p;fixed=[l]
    for n,k in vals[1:]:
        fixed.append((k+1)/(n+2) if n>=20 else l);p=(k+20*p)/(n+20)
    return [l,fixed[-1],float(np.mean(fixed)),p]
def met(y,pred):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y))}
def run(roots):
    rows=read(roots);ts=sorted(rows);c=np.array([rows[t] for t in ts]);series=c[:,0];ix=[t for t in range(8,len(ts)-1) if valid(ts,t)]
    test=np.array([[10,11,9],[12,13,10],[11,12,10],[12,14,9]],float);f=features(test,2);assert features(test*2,2)==f;test[3]*=100;assert features(test,2)==f
    f=states(series[:20],8);q=series[:20].copy();q[9:]*=10;assert states(q,8)==f
    data=[(ts[t+1],int(series[t+1]>series[t]),[int(series[t]>series[t-1]),states(series,t)[2],features(c,t)[0][4]],suffix(series,t)) for t in ix]
    results=[]
    for year,mo,endyear,endmonth in [(2018,4,2018,7),(2018,7,2018,10),(2018,10,2019,1),(2019,8,2019,10),(2019,11,2020,1)]:
        start=int(dt.datetime(year,mo,1,tzinfo=dt.timezone.utc).timestamp());stop=int(dt.datetime(endyear,endmonth,1,tzinfo=dt.timezone.utc).timestamp())
        tr=[r for r in data if r[0]<start];te=[r for r in data if start<=r[0]<stop];assert tr[-1][0]<te[0][0]
        x=np.array([r[2] for r in tr]);xe=np.array([r[2] for r in te]);y=np.array([r[1] for r in tr]);ev=np.array([r[1] for r in te]);prior=float(y.mean());preds=[]
        for j,k in enumerate([2,48,8]):
            n=np.bincount(x[:,j],minlength=k);w=np.bincount(x[:,j],weights=y,minlength=k);q=(w+1)/(n+2);valid_=n[xe[:,j]]>=20;prob=np.where(valid_,q[xe[:,j]],prior if j==0 else p0)
            if j==0:p0=prob
            preds.append(prob>prior)
        model=new()
        for r in tr:update(model,r[3],r[1])
        preds.append(np.array([estimates(model,r[3])[3] for r in te])>prior)
        state_=20261227
        def rand():
            nonlocal state_
            state_^=(state_<<13)&0xffffffff;state_^=state_>>17;state_^=(state_<<5)&0xffffffff;state_&=0xffffffff
            return state_/4294967296
        samples=[]
        for _ in range(1000):
            s=[]
            while len(s)<len(te):
                a=int(rand()*len(te));s.extend((a+np.arange(24))%len(te))
            samples.append(s[:len(te)])
        ix_=np.array(samples,dtype=np.int32);yb=ev[ix_];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);arms=[]
        for name,p in zip(["LAST","RANK","DOM","HIER"],preds):
            m=met(ev,p);bp=preds[0];diff=(p==ev).astype(int)-(bp==ev).astype(int);delta=diff[ix_];ds=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            arms.append({"name":name,"scores":m,"delta":m["ba"]-met(ev,bp)["ba"],"lower":float(np.sort(ds)[49]),"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"flips":int((p!=bp).sum())})
        results.append({"window":f"{year}-{mo:02d}","train":len(y),"test":len(ev),"arms":arms})
    return {"fixtures":"PASS","hashes":HASHES,"windows":results}
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

