"""H1 splice robustness clock. Four pinned Bitstamp native directories."""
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






def emit(v):
    v=np.asarray(v,dtype=np.int64);w=v&15;l=w&1
    blocks=np.array([(v>>(4*i))&15 for i in range(1,5)])
    bits=np.arange(4,dtype=np.int64)
    A=((w[:,None]>>bits)&1)
    B=((blocks[:,:,None]>>bits)&1)
    D=(B!=A).sum(axis=2);R=(B[:,:,::-1]!=A).sum(axis=2);C=4-D
    m=D.min(axis=0);k=(D==m).sum(axis=0);j=D.argmin(axis=0)
    Y=np.array([(v>>(4*i-1))&1 for i in range(1,5)])
    def vote(y,mask):
        q=((2*y-1)*mask).sum(axis=0);return np.where(q==0,l,(q>0).astype(int))
    close=vote(Y,D==m);far=vote(Y,D==D.max(axis=0));allv=vote(Y,np.ones_like(Y))
    SD=np.minimum(D,4-D);sv=vote(np.where(D>2,1-Y,Y),(SD==SD.min(axis=0))&(D!=2))
    keys=np.array([l,w,5*l+m,4*l+k-1,4*l+j,20*l+4*m+k-1,20*l+4*m+j,5*l+D[0],5*l+R.min(axis=0),5*l+C.min(axis=0),2*l+Y[0],2*l+allv,2*l+close,2*l+far,2*l+sv])
    return keys,(m<D[0],k>1,R.min(axis=0)!=m,C.min(axis=0)!=m,close!=allv,sv!=close,far!=close)
def fixtures():
    counts=np.zeros(7,dtype=np.int64)
    for i in range(0,1<<20,1<<14):
        _,diff=emit(np.arange(i,i+(1<<14)));counts+=np.array([np.sum(x) for x in diff])
    assert counts.tolist()==[631248,443584,458152,669216,283072,233712,479112]
    return counts.tolist()

from itertools import product
def replay(x,z,xx,y,s,mode):
    from collections import deque
    h=deque(zip(x,z));a=np.stack([np.bincount(x[z==q],minlength=s) for q in range(2)]);p=[];checks=0
    for i,(k,v) in enumerate(zip(xx,y)):
        if i%50==0 or i==len(xx)-1:
            b=np.zeros((2,s),dtype=int)
            for u,q in h:b[q,u]+=1
            assert np.array_equal(a,b);checks+=1
        q=(a[:,k]+4/s)/(a.sum(axis=1)+4);p.append(q[1]/q.sum())
        if mode:
            a[v,k]+=1;h.append((k,v))
            if mode==2:u,w=h.popleft();a[w,u]-=1;assert a[w,u]>=0
    return np.array(p),checks
def test():
    n=0
    for bits in product(range(2),repeat=8):
        x=np.array([0,1,1,0,1,0,0,1]);y=np.array(bits);v=y[4:].copy();v[2:]=1-v[2:]
        for mode in range(3):
            p,_=replay(x[:4],y[:4],x[4:],y[4:],2,mode);q,_=replay(x[:4],y[:4],x[4:],v,2,mode);assert np.array_equal(p[:3],q[:3]);n+=1
    return n

def run(roots):
    fixture=fixtures();feedback=test();rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t][3] for t in ts]);sg=np.r_[0,(np.diff(c)>0).astype(int)]
    ix=np.array([t for t in range(20,len(ts)-1) if ts[t+1]-ts[t-20]==21*3600]);tt=ts[ix+1];y=sg[ix+1]
    words=np.zeros(len(ix),dtype=np.int64)
    for k in range(20):words|=sg[ix-k]<<k
    X=emit(words)[0][[0,2,8,12,14]]
    names=['LAST','MIN','REVERSE-MIN','CLOSE','SIGNED'];sizes=[2,10,10,4,4]
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=tt<stamp(2019,1);out=[];checks=0
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(tt>=lo)&(tt<hi);z=y[te];n=len(z);p=[];arm=[]
        for j,(name,x,s) in enumerate(zip(names,X,sizes)):
            q=[]
            for mode,label in enumerate(['FIXED','CUMUL','ROLL']):
                v,c=replay(x[tr],y[tr],x[te],z,s,mode);checks+=c;q.append(v);p.append(v);arm.append((name+'-'+label,j,mode))
            assert q[0][0]==q[1][0]==q[2][0]
        d=np.array(p)>.5
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def cmp(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,classes=np.bincount(z,minlength=2).tolist(),results=[dict(name=name,ba=BA(d[i]==z),raw=float((d[i]==z).mean()),vsFixed=cmp(d[i],d[3*j]),vsLASTsame=cmp(d[i],d[mode])) for i,(name,j,mode) in enumerate(arm)]))
    return dict(fixtures=1<<20,fixtureDistinctions=fixture,feedback=feedback,recomputes=checks,hashes=HASHES,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
