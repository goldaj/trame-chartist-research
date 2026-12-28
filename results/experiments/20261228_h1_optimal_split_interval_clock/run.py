"""TRAME H1 minimax split interval clock. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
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
            rows[t]=tuple(int(v) for v in vals)
    return rows





from itertools import product
from fractions import Fraction
def sign(x):return int(x>0)-int(x<0)
def opts(w):
    cost=[max(max(w[:i])-min(w[:i]),max(w[i:])-min(w[i:])) for i in range(1,len(w))]
    v=min(cost);ks=[i+1 for i,c in enumerate(cost) if c==v]
    assert ks==list(range(ks[0],ks[-1]+1))
    return ks[0],ks[-1],v
def interval(w,r):
    lo,hi=1,len(w)-1
    for a in range(4):
        for b in range(a+r+1,4):
            x=[i for i,v in enumerate(w) if v==a];y=[i for i,v in enumerate(w) if v==b]
            if not x or not y:continue
            if x[-1]<y[0]:lo=max(lo,x[-1]+1);hi=min(hi,y[0])
            elif y[-1]<x[0]:lo=max(lo,y[-1]+1);hi=min(hi,x[0])
            else:return None
    return (lo,hi) if lo<=hi else None
def parse(w,policy,clock=None):
    word=[];out=[];events=[];last=len0=0;prev=None
    for i,r in enumerate(w):
        if policy=='CLOCK-LAG' and i==0:out.append((0,0));continue
        word.append(r);n=len(word);cur=opts(word) if n>=2 else None
        fire=n>=4 and prev is not None and (cur[0]>prev[1] or cur[1]<prev[0] if policy=='DISJOINT' else cur[0]!=prev[0] if policy=='LEFT' else cur[0]==cur[1] and prev[0]!=prev[1] if policy=='UNIQUE' else False)
        close=n==4 if policy=='FIX4' else bool(clock[i-1]) if policy=='CLOCK-LAG' else fire or n==8
        if close:
            last=3*cur[2]+min(2,cur[1]-cur[0]);len0=n;events.append(i);word=[];prev=None
        else:prev=cur
        out.append((last,len0))
    return out,events
def allp(w):
    a,e=parse(w,'DISJOINT');c=[0]*len(w)
    for i in e:c[i]=1
    r=[parse(w,p) for p in ('LEFT','UNIQUE')]+[parse(w,'CLOCK-LAG',c),parse(w,'FIX4')]
    assert r[2][1]==[i+1 for i in e if i+1<len(w)]
    return [a]+[x[0] for x in r],[e]+[x[1] for x in r]
def fixtures():
    nf=distinct=nr=checks=0
    for w in product(range(4),repeat=7):
        a,e=allp(w);distinct+=e[0]!=e[1];nr+=bool(e[0])
        for j in range(2,len(w)+1):
            q=w[:j];o=opts(q);assert interval(q,o[2])==o[:2]
            if o[2]>0:assert interval(q,o[2]-1) is None
            b,_=allp(q);assert all(x[j-1]==z[-1] for x,z in zip(a,b));checks+=1
        nf+=1
    assert distinct==5090 and nr==6160 and checks==98304
    return nf,distinct,nr,checks
def run(roots):
    nf,distinct,nr,checks=fixtures();rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t][3] for t in ts]);sg=np.r_[0,(np.diff(c)>0).astype(int)]
    st=np.zeros((len(ts),5,2),dtype=int);edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)];closures=np.zeros(5,dtype=int)
    for i,j in zip(edges[:-1],edges[1:]):
        r=[Fraction(int(c[t+1])-int(c[t]),int(c[t])) for t in range(i,j-1)];w=[]
        for t in range(16,len(r)):
            a=sorted(abs(x) for x in r[t-16:t]);md=(a[7]+a[8])/2;x=r[t];w.append(0 if x<0 and abs(x)>md else 1 if x<0 else 3 if abs(x)>md else 2)
        z,e=allp(w);st[i+17:j]=np.array(z).transpose(1,0,2);closures+=np.array([len(v) for v in e])
    ix=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*3600]);tt=ts[ix+1];y=sg[ix+1];last=sg[ix]
    assert all(st[ix,:,1].flat) and all(st[ix-1,0,1])
    joint=lambda q:12*last+q[:,0]
    X=[last,9*last+st[ix,0,1]]+[joint(st[ix,j]) for j in range(5)]+[joint(st[ix-1,0])]
    names=['LAST','AGE','DISJOINT','LEFT','UNIQUE','CLOCK-LAG','FIX4','TOKEN-LAG'];sizes=[2,18]+[24]*6
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=tt<stamp(2019,1);out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(tt>=lo)&(tt<hi);z=y[te];n=len(z);p=[]
        for x,s in zip(X,sizes):
            f=np.array([np.bincount(x[tr&(y==q)],minlength=s)+4/s for q in (0,1)]);f/=f.sum(axis=1)[:,None]
            p.append(f[1,x[te]]/(f[0,x[te]]+f[1,x[te]]))
        d=np.array(p)>.5
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def cmp(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok])
            return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,classes=np.bincount(z,minlength=2).tolist(),route_vs=[int((X[2][te]!=X[j][te]).sum()) for j in range(3,8)],results=[dict(name=name,ba=BA(d[i]==z),raw=float((d[i]==z).mean()),vsLAST=cmp(d[i],d[0]),vsLEFT=cmp(d[i],d[3]),vsCLOCK=cmp(d[i],d[5])) for i,name in enumerate(names)]))
    return dict(fixtures=nf,tie_distinct=distinct,disjoint_count=nr,interval_checks=checks,closures=closures.tolist(),hashes=HASHES,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
