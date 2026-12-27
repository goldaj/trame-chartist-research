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
            rows[t]=tuple(Fraction(z[k]) for k in ('open','high','low','close','volume'))
    return rows

NAMES=["MAG","VOL","LOC","BODY","JOINT"]
SIZES=[4,4,4,4,32]
def evidence(k,y,size):
    c=np.stack([np.bincount(k[y==a],minlength=size) for a in (0,1)]);p=c/c.sum(axis=1,keepdims=True)
    return c,p[1]-p[0]
def decision(k,y,size):
    c=np.stack([np.bincount(k[y==a],minlength=size)+.5 for a in (0,1)]);p=c/c.sum(axis=1,keepdims=True);return (p[1]>p[0]).astype(int)
def potential(d,size):
    d=d.reshape(2,-1);coarse=.5+.25*np.abs(d.sum(axis=1)).sum();fine=.5+.25*np.abs(d).sum()
    gain=.5*np.minimum(np.maximum(d,0).sum(axis=1),np.maximum(-d,0).sum(axis=1)).sum()
    assert abs(fine-coarse-gain)<1e-12
    return dict(coarse=float(coarse),fine=float(fine),gain=float(gain))
def run(roots):
    rows=read(roots);data=[]
    for t in sorted(rows):
        if t+3600 not in rows or not all(t-k*3600 in rows for k in range(35)):continue
        p=[rows[t-k*3600] for k in range(34,-1,-1)];o,h,l,c,v=p[-1]
        if min(x[4] for x in p[-31:])<=0:continue
        ret=np.array([math.log(p[i][3]/p[i-1][3]) for i in range(1,len(p))]);s=int(c>p[-2][3])
        mag=int(abs(ret[-1])>=np.median(abs(ret[-31:-1])));vol=int(v>=np.median([float(x[4]) for x in p[-31:-1]]));loc=int(2*c>h+l);body=int(c>o)
        j=8*mag+4*vol+2*loc+body;data.append((t+3600,[s,2*s+mag,2*s+vol,2*s+loc,2*s+body,16*s+j],int(rows[t+3600][3]>c)))
    t0=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp());split=int(dt.datetime(2018,7,1,tzinfo=dt.timezone.utc).timestamp());tr=[a for a in data if a[0]<t0];te=[a for a in data if a[0]>=t0]
    yt=np.array([a[2] for a in tr]);y=np.array([a[2] for a in te]);idx=np.arange(len(y));xt=np.array([a[1] for a in tr]);xe=np.array([a[1] for a in te]);a=np.array([z[0]<split for z in tr]);b=~a
    base=decision(xt[:,0],yt,2);base_e=base[xe[:,0]]
    groups=np.split(idx,np.where(np.diff([r[0] for r in te])!=3600)[0]+1)
    rng=np.random.default_rng(20261227);ix=np.concatenate([g[((rng.integers(0,len(g),size=(1000,math.ceil(len(g)/24)))[:,:,None]+np.arange(24))%len(g)).reshape(1000,-1)[:,:len(g)]] for g in groups],axis=1);yy=y[ix]
    def ba(x):return float((x[y==0].mean()+x[y==1].mean())/2)
    def cmp(a,b):
        d=(a==y).astype(int)-(b==y).astype(int);dt=d[ix];s0=((dt*(yy==0)).sum(axis=1)/(yy==0).sum(axis=1)+(dt*(yy==1)).sum(axis=1)/(yy==1).sum(axis=1))/2
        return dict(ba=ba(a==y),delta=ba(d),lower=float(np.sort(s0)[50]),flips=int((a!=b).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum()))
    result=[]
    for j,(n,size) in enumerate(zip(NAMES,SIZES),1):
        coarse=np.arange(size)//(size//2);assert np.array_equal(coarse[xt[:,j]],xt[:,0]) and np.array_equal(coarse[xe[:,j]],xe[:,0])
        ca,da=evidence(xt[a,j],yt[a],size);cb,db=evidence(xt[b,j],yt[b],size);cf,df=evidence(xt[:,j],yt,size);ct,dtest=evidence(xe[:,j],y,size)
        sa=da.reshape(2,-1).sum(axis=1);sb=db.reshape(2,-1).sum(axis=1);fine=decision(xt[:,j],yt,size)
        support=(ca.sum(axis=0)>=20)&(cb.sum(axis=0)>=20)
        stable=(sa[coarse]*da<0)&(sb[coarse]*db<0)&(np.sign(da)==np.sign(db))&(np.sign(sa[coarse])==np.sign(sb[coarse]))&((sa[coarse]>0)==base[coarse])&((sb[coarse]>0)==base[coarse])&((da>0)==fine)&(fine!=base[coarse])
        gate=stable&support;gd=np.where(gate,fine,base[coarse]);result.append(dict(name=n,trainA=potential(da,size),trainB=potential(db,size),trainAll=potential(df,size),testOracle=potential(dtest,size),support_cells=int(support.sum()),gate_cells=int(gate.sum()),gate_test_origins=int(gate[xe[:,j]].sum()),FREE=cmp(fine[xe[:,j]],base_e),GATE=cmp(gd[xe[:,j]],base_e)))
    return dict(fixtures="PASS",hashes=HASHES,train=len(tr),trainA=int(a.sum()),trainB=int(b.sum()),test=len(te),groups=list(map(len,groups)),base=ba(base_e==y),results=result)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
