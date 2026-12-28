"""TRAME H1 parity factorization. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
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
from collections import Counter
def sign(x):return int(x>0)-int(x<0)
def edge(a,b):
    if a==b:return 0
    i,j=sorted((int(a),int(b)))
    return 1<<[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)].index((i,j))
def parse(states,policy,clock=None):
    anchor=None;prior=None;age=0;parity=0;union=0;last=0;nlast=0;result=[];events=[]
    for i,x in enumerate(states):
        x=int(x)
        if anchor is None:anchor=x;prior=x;result.append((0,0));continue
        e=edge(prior,x);parity^=e;union|=e;prior=x;age+=1
        fired=age>=3 and x==anchor and (parity!=0 if policy=='PARITY' else union!=0 if policy=='UNION' else True)
        close=age==4 if policy=='FIX4' else bool(clock[i-1]) if policy=='CLOCK-LAG' else fired or age==8
        if close:
            last=parity;nlast=age;events.append((i,age));anchor=x;age=0;parity=union=0
        result.append((last,nlast))
    return result,events
def allp(w):
    a,e=parse(w,'PARITY');c=[0]*len(w)
    for i,n in e:c[i]=1
    r=[parse(w,p) for p in ('UNION','RETURN','FIX4')]+[parse(w,'CLOCK-LAG',c)]
    # the first control word begins one observation earlier but all future windows have exact shifted clocks
    assert [i for i,n in r[-1][1]]==[i+1 for i,n in e if i+1<len(w)]
    return [a]+[x[0] for x in r]
def fixtures():
    n=diff=0
    for w in product(range(4),repeat=7):
        a=allp(w);diff+=a[0]!=a[1]
        for j in range(1,len(w)+1):assert all(x[j-1]==z[-1] for x,z in zip(a,allp(w[:j])))
        # independent parity oracle and odd degree endpoints
        es=Counter(tuple(sorted((x,y))) for x,y in zip(w,w[1:]) if x!=y)
        deg=[sum(v for e,v in es.items() if k in e)%2 for k in range(4)]
        assert deg==[int((k==w[0])!=(k==w[-1])) for k in range(4)]
        n+=1
    assert diff>0
    return n,diff
def syn(m):
    d=0
    for i,(a,b) in enumerate([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]):
        if m&(1<<i):d^=(1<<a)|(1<<b)
    return d
syndromes=[0,3,5,6,9,10,12]
legal=[m for m in range(64) if syn(m) in syndromes]
def factor(m):return syndromes.index(syn(m)),m>>3
def run(roots):
    nf,distinct=fixtures();assert len(legal)==56
    assert len(set(map(factor,legal)))==56
    for i in range(7):
        assert len({factor(m)[1] for m in legal if factor(m)[0]==i})==8
    for m in range(64):
        if m not in legal:assert syn(m)==15
    # every path code is legal, and coefficients reconstruct the original
    inverse={factor(m):m for m in legal}
    rows=read(roots);ts=np.array(sorted(rows));ohlc=np.array([rows[t] for t in ts]);o,h,l,c=ohlc.T
    sg=np.r_[0,(np.diff(c)>0).astype(int)]
    wick=(h-np.maximum(o,c)>np.minimum(o,c)-l).astype(int)
    states=2*sg+wick;st=np.zeros((len(ts),5,2),dtype=int)
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    for i,j in zip(edges[:-1],edges[1:]):st[i+1:j]=np.array(allp(states[i+1:j])).transpose(1,0,2)
    ix=np.array([t for t in range(22,len(ts)-1) if ts[t+1]-ts[t-22]==23*3600]);tt=ts[ix+1];y=sg[ix+1];last=sg[ix];m=st[ix,0,0]
    z=np.array([factor(int(x)) for x in m])
    assert np.array_equal(m,[inverse[tuple(x)] for x in z])
    S,C=z.T
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=tt<stamp(2019,1);out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(tt>=lo)&(tt<hi);v=y[te];n=len(v);p=[]
        def table(x,size):
            f=np.array([np.bincount(x[tr&(y==q)],minlength=size)+4/size for q in (0,1)])
            return f/f.sum(axis=1)[:,None]
        f=table(last,2);p.append(f[1,last[te]]/(f[0,last[te]]+f[1,last[te]]))
        for x,size in [(64*last+m,128),(56*last+8*S+C,112),(7*last+S,14),(8*last+C,16)]:
            f=table(x,size);p.append(f[1,x[te]]/(f[0,x[te]]+f[1,x[te]]))
        # pooled naive factorization preserving last class likelihood under same prior mass
        FL=table(last,2);FS=table(7*last+S,14).reshape((2,2,7));FC=table(8*last+C,16).reshape((2,2,8))
        FS/=FS.sum(axis=2)[:,:,None];FC/=FC.sum(axis=2)[:,:,None]
        l=last[te];ss=S[te];cc=C[te]
        prob=FL[:,l]*FS[:,l,ss]*FC[:,l,cc];p.append(prob[1]/prob.sum(axis=0))
        names=['LAST','PARITY','LEGAL','SYNDROME','CYCLE','FACTOR']
        d=np.array(p)>.5
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(w):return float((w[v==0].mean()+w[v==1].mean())/2)
        def cmp(a,b):
            r=(a==v).astype(int)-(b==v).astype(int);yy=v[bi];vv=r[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok])
            return dict(delta=BA(r),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((r==1).sum()),harms=int((r==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,classes=np.bincount(v,minlength=2).tolist(),support=int(len(set((64*last+m)[tr]))),syndromes=np.bincount(S[te],minlength=7).tolist(),recode_checks=n,results=[dict(name=name,ba=BA(d[i]==v),raw=float((d[i]==v).mean()),vsLAST=cmp(d[i],d[0]),vsPARITY=cmp(d[i],d[1]),vsLEGAL=cmp(d[i],d[2]),vsSYNDROME=cmp(d[i],d[3]),vsCYCLE=cmp(d[i],d[4])) for i,name in enumerate(names)]))
    return dict(fixtures=nf,legal=len(legal),distinct=distinct,hashes=HASHES,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
