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
            rows[t]=[c,hi,lo,v]
    return rows

NAMES=["LAST","MDL-8","MDL-12","MDL-LAST-FORCED","NO-PENALTY-12","ONE-SPLIT-12"]
def L(y):
    n1=int(y.sum());n0=len(y)-n1;return math.lgamma(n0+.5)+math.lgamma(n1+.5)-math.lgamma(len(y)+1)-math.log(math.pi)
def fit(X,y,avail,depth,pen,forced=False):
    p=(y.sum()+.5)/(len(y)+1);m=dict(p=p,n=len(y));best=None;gain=0
    if depth==0 or not avail:return m
    parent=L(y)
    for j in ([0] if forced else avail):
        mask=X[:,j]==1
        if min(mask.sum(),(~mask).sum())<20:continue
        g=L(y[mask])+L(y[~mask])-parent-(math.log(2*len(avail)) if pen else 0)
        if forced or g>gain:
            best=(j,mask);gain=g
    if best is not None:
        j,mask=best;a=[k for k in avail if k!=j];m["j"]=j;m["g"]=[fit(X[~mask],y[~mask],a,depth-1,pen),fit(X[mask],y[mask],a,depth-1,pen)]
    return m
def score(m,w):
    while "g" in m:m=m["g"][w[m["j"]]]
    return m["p"]
def stats(n):
    if "g" not in n:return dict(leaves=1,depth=0,minLeaf=n["n"])
    a,b=map(stats,n["g"]);return dict(leaves=a["leaves"]+b["leaves"],depth=1+max(a["depth"],b["depth"]),minLeaf=min(a["minLeaf"],b["minLeaf"]))
def run(roots):
    yy=[0,1,1,0,1,0,0];n=[0,0];v=0
    for i,y in enumerate(yy):
        v+=math.log((n[y]+.5)/(i+1));n[y]+=1;assert abs(v-L(np.array(yy[:i+1])))<1e-12
    i=np.arange(200);xx=np.column_stack([i%2,(i>>1)%2,np.zeros(200,int)]);m=fit(xx,i%2,[0,1,2],4,True);assert m["j"]==0 and stats(m)["leaves"]==2
    m=fit(xx,(i>>2)%2,[0,1,2],4,True);assert stats(m)["leaves"]==1
    rows=read(roots);ts=np.array(sorted(rows));a=np.array([rows[t] for t in ts]);c=a[:,0];h=a[:,1];l=a[:,2];vol=a[:,3];r=np.zeros(len(c));r[1:]=np.log(c[1:]/c[:-1]);ran=np.log(h/l)
    data=[]
    for t in range(31,len(ts)-1):
        if ts[t+1]-ts[t-31]!=32*3600:continue
        w=[int(r[t-j]>0) for j in range(8)]+[int(abs(r[t])>=np.median(abs(r[t-30:t]))),int(vol[t]>=np.median(vol[t-30:t])),int(ran[t]>=np.median(ran[t-30:t])),int(math.log(c[t])>(math.log(h[t])+math.log(l[t]))/2)]
        data.append((ts[t+1],w,int(r[t+1]>0)))
    cut=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[x for x in data if x[0]<cut];te=[x for x in data if x[0]>=cut];X=np.array([x[1] for x in tr]);Y=np.array([x[2] for x in tr]);E=np.array([x[1] for x in te]);y=np.array([x[2] for x in te]);prior=Y.mean()
    ms=[fit(X,Y,[0],1,True,True),fit(X,Y,list(range(8)),4,True),fit(X,Y,list(range(12)),4,True),fit(X,Y,list(range(12)),4,True,True),fit(X,Y,list(range(12)),4,False),fit(X,Y,list(range(12)),1,True)]
    pp=np.array([[score(m,w) for w in E] for m in ms]);dec=pp>prior
    rng=np.random.default_rng(20261227);ix=((rng.integers(0,len(te),size=(1000,math.ceil(len(te)/24)))[:,:,None]+np.arange(24))%len(te)).reshape(1000,-1)[:,:len(te)];yb=y[ix]
    def ba(ok):return float(np.mean([ok[y==a].mean() for a in [0,1]]))
    results=[]
    for j,n in enumerate(NAMES):
        p=dec[j];d=(p==y).astype(int)-(dec[0]==y).astype(int);b=d[ix];s=((b*(yb==0)).sum(axis=1)/(yb==0).sum(axis=1)+(b*(yb==1)).sum(axis=1)/(yb==1).sum(axis=1))/2;st=stats(ms[j]);assert st["depth"]<=4 and st["minLeaf"]>=20
        results.append(dict(name=n,ba=ba(p==y),nll=float(-np.log(np.where(y,pp[j],1-pp[j])).mean()),structure=st,delta=ba(d),lower=float(np.sort(s)[50]),flips=int((p!=dec[0]).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum())))
    return dict(fixtures="PASS",hashes=HASHES,train=len(tr),test=len(te),results=results)
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
