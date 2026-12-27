"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
from fractions import Fraction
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
            rows[t]=Fraction(z['close'])
    return rows

LENS=[1,2,4,8,12]
def oracle(k,y,base,cnt,restricted):
    size=len(cnt);n=np.bincount(y,minlength=2)
    a=np.stack([np.bincount(k[y==j],minlength=size) for j in (0,1)])
    weights=.5*a/n[:,None];chosen=np.maximum(weights[0],weights[1])
    eligible=(cnt>=20)&(a.sum(axis=0)>=20)
    if restricted:
        mask=base==y;fallback=np.stack([np.bincount(k[(y==j)&mask],minlength=size)*(.5/n[j]) for j in (0,1)]).sum(axis=0)
        chosen=np.where(eligible,chosen,fallback)
    return dict(score=float(chosen.sum()),eligible=int(a[:,eligible].sum()) if restricted else len(y),cells=int((a.sum(axis=0)>0).sum()),singletons=int((a.sum(axis=0)==1).sum()))
for z in range(1,15):
    y=np.array([(z>>i)&1 for i in range(4)]);k=np.array([0,1,0,1]);n=np.bincount(y,minlength=2);v=oracle(k,y,np.zeros(4,dtype=int),np.zeros(2,dtype=int),False)["score"]
    p=max(sum(.5/n[y[i]] for i in range(4) if ((j>>k[i])&1)==y[i]) for j in range(4));assert abs(v-p)<1e-12
def run(roots):
    rows=read(roots);data=[]
    for t in sorted(rows):
        if t+3600 not in rows or not all(t-k*3600 in rows for k in range(35)):continue
        s=[int(rows[t-k*3600]>rows[t-(k+1)*3600]) for k in range(11,-1,-1)]
        keys=[sum(v<<(l-1-i) for i,v in enumerate(s[-l:])) for l in LENS];data.append((t+3600,keys,int(rows[t+3600]>rows[t])))
    cut=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[a for a in data if a[0]<cut];te=[a for a in data if a[0]>=cut];yt=np.array([a[2] for a in tr]);y=np.array([a[2] for a in te]);idx=np.arange(len(y));xt=np.array([a[1] for a in tr]);xe=np.array([a[1] for a in te])
    dec=[];counts=[]
    for j,l in enumerate(LENS):
        c=np.array([np.bincount(xt[yt==a,j],minlength=2**l) for a in (0,1)]);counts.append(c.sum(axis=0));p=c+.5;p=p/p.sum(axis=1,keepdims=True)
        dec.append((p[1,xe[:,j]]>p[0,xe[:,j]]).astype(int))
    groups=np.split(idx,np.where(np.diff([a[0] for a in te])!=3600)[0]+1);assert len(groups)==2
    rng=np.random.default_rng(20261227);ix=np.concatenate([g[((rng.integers(0,len(g),size=(1000,math.ceil(len(g)/24)))[:,:,None]+np.arange(24))%len(g)).reshape(1000,-1)[:,:len(g)]] for g in groups],axis=1);yy=y[ix]
    def ba(x):return float((x[y==0].mean()+x[y==1].mean())/2)
    def cmp(a,b):
        d=(a==y).astype(int)-(b==y).astype(int);dt=d[ix];s0=((dt*(yy==0)).sum(axis=1)/(yy==0).sum(axis=1)+(dt*(yy==1)).sum(axis=1)/(yy==1).sum(axis=1))/2
        return dict(delta=ba(d),lower=float(np.sort(s0)[50]),flips=int((a!=b).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum()))
    result=[]
    def stats(x):return dict(mean=float(np.mean(x)),p95=float(np.sort(x)[int(.95*len(x))]))
    for j,l in enumerate(LENS):
        k=xe[:,j];cnt=counts[j];free=oracle(k,y,dec[0],cnt,False);supported=oracle(k,y,dec[0],cnt,True)
        iid=np.random.default_rng(729+l*10007);br=np.random.default_rng(821+l*10007);a=[];b=[];c=[];d=[]
        for _ in range(64):
            p=iid.permutation(k);a.append(oracle(p,y,dec[0],cnt,False)["score"]);b.append(oracle(p,y,dec[0],cnt,True)["score"])
            q=k.copy()
            for g in groups:
                n=len(g)//24;block=g[:n*24].reshape(n,24);q[block.ravel()]=k[block[br.permutation(n)].ravel()]
            assert np.array_equal(np.bincount(q,minlength=len(cnt)),np.bincount(k,minlength=len(cnt)))
            c.append(oracle(q,y,dec[0],cnt,False)["score"]);d.append(oracle(q,y,dec[0],cnt,True)["score"])
        result.append(dict(length=l,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),free=free,supported=supported,unseen=int((cnt[k]==0).sum()),iidFree=stats(a),iidSupported=stats(b),blockFree=stats(c),blockSupported=stats(d)))
    return dict(fixtures="PASS",hashes=HASHES,train=len(tr),test=len(te),groups=list(map(len,groups)),results=result)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
