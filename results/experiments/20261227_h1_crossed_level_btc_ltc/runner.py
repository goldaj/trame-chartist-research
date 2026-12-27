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

def bin3(n):return 0 if n==0 else 1 if n<4 else 2
def feature(c,t):
    a,b=c[t-1],c[t];lo,hi=min(a,b),max(a,b)
    hit=[i for i in range(2,34) if lo<c[t-i]<hi]
    return (int(b>a),bin3(len(hit)),0 if not hit else 1 if hit[0]<=8 else 2,abs(math.log(b/a)),bin3(sum(lo<c[t-i]<hi for i in range(34,66))),bin3(sum(abs(c[t-i]/a-1)<.01 for i in range(2,34))))
def run(roots):
    ts,d=read(roots)
    a=np.full(67,9.);a[64]=10;a[65]=15;a[63]=12;a[55]=13;a[53]=15;fx=feature(a,65)
    assert fx[0:3]==(1,1,1) and fx[4]==0
    f2=feature(a*3,65);assert fx[:3]==f2[:3] and fx[4:]==f2[4:]
    rev=a.copy();rev[64],rev[65]=rev[65],rev[64];f2=feature(rev,65);assert f2[0]==0 and f2[1:3]==fx[1:3] and f2[4]==fx[4]
    a[66]=1.e9;assert fx==feature(a,65)
    cases=[];excl=0
    for t in range(65,len(ts)-1):
        if ts[t+1]-ts[t-65]!=66*3600:continue
        if np.min(d[:,t-65:t+1,1])<=0:excl+=1;continue
        cases.append((ts[t+1],[feature(d[i,:,0],t) for i in range(2)],(d[:,t+1,0]>d[:,t,0]).astype(int)))
    cut=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=[x for x in cases if x[0]<cut];te=[x for x in cases if x[0]>=cut]
    names=["LAST","MAG","CROSS","AGE","CROSS-AGE","LAG","DENSITY"];sizes=[2,6,6,6,18,6,6]
    def keys(f,q):
        s,c,a,m,l,d=f;mag=int(m>=q[0])+int(m>=q[1]);return [s,s*3+mag,s*3+c,s*3+a,s*9+c*3+a,s*3+l,s*3+d]
    rng=np.random.default_rng(20261227);idx=np.concatenate([(rng.integers(0,len(te),size=(1000,math.ceil(len(te)/24)))[:,:,None]+np.arange(24))%len(te)],axis=0).reshape(1000,-1)[:,:len(te)]
    out=[]
    for g,asset in enumerate(["BTC","LTC"]):
        v=sorted(x[1][g][3] for x in tr);q=[v[len(v)//3],v[2*len(v)//3]];tx=np.asarray([keys(x[1][g],q) for x in tr]);ty=np.array([x[2][g] for x in tr]);ex=np.asarray([keys(x[1][g],q) for x in te]);y=np.array([x[2][g] for x in te]);pred=[]
        for j,k in enumerate(sizes):
            f=np.array([np.bincount(tx[ty==a,j],minlength=k)+.5 for a in range(2)])
            f/=f.sum(axis=1,keepdims=True);pred.append((f[1,ex[:,j]]>f[0,ex[:,j]]).astype(int))
        def ba(z,m):return float(np.mean([z[m&(y==a)].mean() for a in [0,1]]))
        yb=y[idx];b0=(yb==0);b1=(yb==1)
        def cmp(p,b):
            delta=(p==y).astype(int)-(b==y).astype(int);ds=delta[idx];bs=((ds*b0).sum(axis=1)/b0.sum(axis=1)+(ds*b1).sum(axis=1)/b1.sum(axis=1))/2
            return dict(delta=ba(delta,np.ones(len(y),bool)),lower=float(np.sort(bs)[50]),flips=int((p!=b).sum()),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()))
        ms=np.array([dt.datetime.fromtimestamp(x[0],tz=dt.timezone.utc).month for x in te])
        out.append(dict(asset=asset,results=[dict(name=n,ba=ba(p==y,np.ones(len(y),bool)),nov=ba(p==y,ms==11),dec=ba(p==y,ms==12),vsLAST=cmp(p,pred[0]),vsMAG=cmp(p,pred[1])) for n,p in zip(names,pred)]))
    return dict(fixtures="PASS",hashes=H,train=len(tr),test=len(te),excluded_volume=excl,results=out)
if __name__=="__main__":
    assert len(sys.argv)==3
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
