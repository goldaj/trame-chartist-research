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
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])
def loss(p,y):return -np.log(np.where(y,p,1-p))
assert loss(np.array([.9]),np.array([1]))[0]<loss(np.array([.9]),np.array([0]))[0]
def causal_fixture():
    a=np.array([int(j%3==0) for j in range(14)]);table=np.linspace(.1,.9,256);t=10
    def fields(x):
        word=lambda z:sum(int(x[z-j])*(2**j) for j in range(8))
        return (int(x[t]),table[word(t)],float(loss(table[word(t-1)],x[t])),float(loss(table[word(t-2)],x[t-1])))
    before=fields(a);a[t+1]=1-a[t+1];assert fields(a)==before
causal_fixture()
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t] for t in ts]);l=np.r_[0,(c[1:]>c[:-1]).astype(int)];word=np.zeros(len(ts),int)
    for j in range(8):word+=np.roll(l,j)*(2**j)
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*3600])
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    bound=stamp(2018,7);start=stamp(2019,1)
    pre=valid[ts[valid+1]<bound];tr=valid[(ts[valid+1]>=bound)&(ts[valid+1]<start)];te=valid[ts[valid+1]>=start]
    assert ts[pre[-1]+1]<ts[tr[0]+1] and ts[tr[-1]+1]<ts[te[0]+1]
    pw=fit(word[pre],l[pre+1],256)[word];pl=fit(l[pre],l[pre+1],2)[l]
    assert np.all((pw>0)&(pw<1)) and np.all((pl>0)&(pl<1))
    wloss=loss(np.roll(pw,1),l);lloss=loss(np.roll(pl,1),l);assert np.allclose(wloss[valid],loss(pw[valid-1],l[valid]))
    w=(wloss>np.median(wloss[tr])).astype(int);z=(lloss>np.median(lloss[tr])).astype(int);err=((np.roll(pw,1)>.5)!=l).astype(int);conf=(np.abs(pw-.5)>np.median(np.abs(pw[tr]-.5))).astype(int)
    names=["LAST","WORD-FROZEN","ERR","SURPRISE","SURPRISE-LAG","LAST-SURPRISE","JOINT","CONF"];sizes=[2,2,4,4,4,4,8,4]
    keys=[l,l,2*l+err,2*l+w,2*l+np.roll(w,1),2*l+z,4*l+2*w+z,2*l+conf]
    dec=[(pw>.5).astype(int) if j==1 else (fit(x[tr],l[tr+1],k)[x]>.5).astype(int) for j,(x,k) in enumerate(zip(keys,sizes))]
    out=[]
    for index,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=te[(ts[te+1]>=lo)&(ts[te+1]<hi)];y=l[sel+1];tt=ts[sel+1];edges=np.r_[0,np.flatnonzero(np.diff(tt)!=3600)+1,len(sel)];rng=np.random.default_rng(20261227+index)
        ix=np.concatenate([b+((rng.integers(0,e-b,size=(1000,math.ceil((e-b)/24)))[:,:,None]+np.arange(24))%(e-b)).reshape(1000,-1)[:,:e-b] for b,e in zip(edges[:-1],edges[1:])],axis=1)
        def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
            bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
        result=[dict(name=n,ba=ba(dec[j][sel]==y),vsLAST=cmp(dec[j][sel],dec[0][sel]),vsWORD=cmp(dec[j][sel],dec[1][sel])) for j,n in enumerate(names)]
        out.append(dict(name=name,n=len(sel),discordErr=int((w[sel]!=err[sel]).sum()),discordLag=int((w[sel]!=w[sel-1]).sum()),results=result))
    return dict(fixtures="PASS",hashes=HASHES,pre=len(pre),train=len(tr),test=len(te),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

