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
MONTHS=["2019-08","2019-09","2019-11","2019-12"]
H={"BTC":{m:HASHES[m] for m in MONTHS},"LTC":dict(zip(MONTHS,["baa0f06a3a36976f0e9a54809f30460cffdabb6df4974d21bedb522cdaf9023b","36dd5d174dc1b58ecfbb657b2d7e559b5498fa2da63a094b5447e8d4e6306dac","0059645573760d4b0abf8f996dadfa2e7d61cc87d1a81cef239e3a6161a7dbd9","a50272c8e98d905d327b9ab5c9f705beb78b64285c8d2841f90f1192a8a49497"]))}
def read(roots):
    ts=[];vals=[]
    for i,asset in enumerate(["BTC","LTC"]):
        days=[];v=[]
        for m in MONTHS:
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[asset][m];a=json.loads(raw)["data"];assert a["pair"]==asset+"/USD"
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24;assert len(a["ohlc"])==n
            for j,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+j*3600
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([c,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals)
def state(d,t):
    c=d[:,0];v=d[:,1];r=np.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]))
    return 8*int(r>0)+4*int(c[t]>c[t-3])+2*int(abs(r)>=np.median(h))+int(v[t]>=np.median(v[t-30:t]))
def met(y,pred):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y))}
def fit(x,y,k):
    prior=float(np.mean(y));n=np.bincount(x,minlength=k);w=np.bincount(x,weights=y,minlength=k);return np.where(n>=20,(w+1)/(n+2),prior),prior
def run(roots):
    ts,d=read(roots);fixture=np.array([[float(1+i**2),float(i+1)] for i in range(40)]);f=state(fixture,35);q=fixture.copy();q[:,0]*=2;q[:,1]*=4;assert state(q,35)==f;q[36:]*=100;assert state(q,35)==f
    rows=[];missing=0
    for t in range(31,len(ts)-1):
        if ts[t+1]-ts[t-31]!=32*3600:continue
        if np.min(d[:,t-31:t+1,1])<=0:missing+=1;continue
        rows.append((ts[t+1],[state(d[i],t) for i in range(2)],(d[:,t+1,0]>d[:,t,0]).astype(int)))
    cut=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=[r for r in rows if r[0]<cut];te=[r for r in rows if r[0]>=cut];tx=np.array([r[1] for r in tr]);ty=np.array([r[2] for r in tr]);ex=np.array([r[1] for r in te]);ey=np.array([r[2] for r in te])
    state_=20261227
    def rand():
        nonlocal state_
        state_^=(state_<<13)&0xffffffff;state_^=state_>>17;state_^=(state_<<5)&0xffffffff;state_&=0xffffffff
        return state_/4294967296
    samples=[]
    for _ in range(1000):
        v=[]
        while len(v)<len(te):
            a=int(rand()*len(te));v.extend((a+np.arange(24))%len(te))
        samples.append(v[:len(te)])
    ix=np.array(samples,dtype=np.int32);out=[]
    for g,asset in enumerate(["BTC","LTC"]):
        other=1-g;y=ey[:,g];yb=y[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);month=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).month for r in te]);arms=[]
        for k,grammar in [(2,"LAST"),(16,"DIALECT")]:
            x=ex[:,g]//8 if k==2 else ex[:,g];a=tx//8 if k==2 else tx
            assert len(a[:,g])==len(a[:,other])
            f0,p0=fit(a[:,g],ty[:,g],k);f1,p1=fit(a[:,other],ty[:,other],k);f2,p2=fit(a.ravel(),ty.ravel(),k)
            preds=[f0[x]>p0,f1[x]>p1,f2[x]>p2,((f0[x]-p0)+(f1[x]-p1))/2>0];bp=preds[0]
            if k==2:lp=bp
            for name,p in zip(["NATIVE","EX","POOL","MIX"],preds):
                m=met(y,p);vs={}
                for bname,b in [("NATIVE",bp),("NATIVE_LAST",lp)]:
                    diff=(p==y).astype(int)-(b==y).astype(int);delta=diff[ix];ds=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
                    vs[bname]={"delta":m["ba"]-met(y,b)["ba"],"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"flips":int((p!=b).sum()),"lower":float(np.sort(ds)[49])}
                arms.append({"grammar":grammar,"name":name,"scores":m,"months":[met(y[month==k],p[month==k]) for k in (11,12)],"vs":vs})
        out.append({"asset":asset,"label_sha256":hashlib.sha256("\n".join(f"{r[0]}:{v}" for r,v in zip(te,y)).encode()).hexdigest(),"arms":arms})
    return {"fixtures":"PASS","train_dates":len(tr),"dev_dates":len(te),"excluded_volume":missing,"hashes":H,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==3
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

