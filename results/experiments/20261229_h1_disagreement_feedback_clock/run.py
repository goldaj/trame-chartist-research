"""Causal paired block gate for monthly frozen H1 decoders."""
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
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]),Decimal(str(z['volume'])))
    return rows




















NAMES=['LAST','COUNT8','GLOBAL','E1','E2','BAG2','SECOND','E2-LAG2','HOUR2','E2-INVERSE','E2-ONLINE','HOUR2-ONLINE']
def ba(ok,y):return .5*(ok[...,y==0].mean(axis=-1)+ok[...,y==1].mean(axis=-1))
def state(e,d):
    a=e[-1] if len(e)>=1 else -1
    b=e[-2] if len(e)>=2 else -1
    return (0,a,2*b+a if b>=0 else -1,a+b if b>=0 else -1,b,2*e[-4]+e[-3] if len(e)>=4 else -1,3*(d[-2]+1)+(d[-1]+1) if len(d)>=2 else -1)
def stream(seq,models):
    e=[];d=[];out=[];previous=None
    for t,y,feat in seq:
        if previous is not None and t-previous!=3600:e=[];d=[]
        l,r=[int(models[j][feat[j]]) for j in range(2)]
        k=state(e,d);contest=l!=r;out.append((t,y,l,r,contest,k))
        win=int(y==r)
        if contest:e.append(win)
        d.append(2*win-1 if contest else 0);previous=t
    return out
def table():return [np.zeros(2,dtype=int),[{} for _ in range(7)]]
def update(tab,z):
    t,y,l,r,contest,keys=z;tab[0][y]+=1
    if not contest:return
    win=int(y==r)
    for j,k in enumerate(keys):
        if k<0:continue
        if k not in tab[1][j]:tab[1][j][k]=np.zeros(4,dtype=int)
        tab[1][j][k][y*2+win]+=1
def gate(tab,j,k,inv=False):
    a=tab[1][j].get(k)
    if a is None or sum(a)<12 or min(tab[0])<=0:return False
    diff=(a[1]-a[0])*tab[0][1]+(a[3]-a[2])*tab[0][0]
    return bool(diff<0 if inv else diff>0)
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    bases=[];prefix=0
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            def feat(data):
                w=[int(data[j][0]>data[j-1][0]) for j in range(i-7,i+1)]
                return w[-1],9*w[-1]+sum(w)
            f=feat(z)
            if i%31==0:assert f==feat(z[:i+1]);prefix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),f))
    tr=[z for z in bases if z[0]<stamp(2018,7)];assert len(tr)==4215
    cal=[z for z in bases if stamp(2018,7)<=z[0]<stamp(2019,1)]
    models=[]
    for j,k in enumerate([2,18]):
        c=np.zeros((2,k));n=np.zeros(2)
        for t,y,f in tr:c[y,f[j]]+=1;n[y]+=1
        assert np.all(c.sum(axis=1)==n)
        p=(c+4/k)/(n[:,None]+4);models.append(p[1]>p[0])
    fixtures=0
    import itertools
    for length in range(7):
        for d in itertools.product((-1,0,1),repeat=length):
            e=[int(x==1) for x in d if x];k=state(e,d)
            assert all(-1<=v<=m for v,m in zip(k,[0,1,3,2,1,3,8]))
            if len(e)>=2:assert k[3]==(k[2]>>1)+(k[2]&1)
            fixtures+=1
    cs=stream(cal,models);fixed=table()
    for z in cs:update(fixed,z)
    out=[];statePrefix=0
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=[z for z in bases if lo<=z[0]<hi];assert len(te)==1335
        ss=stream(te,models)
        for i in range(0,len(ss),31):assert stream(te[:i+1],models)[-1]==ss[i];statePrefix+=1
        online=table()
        for z in cs:update(online,z)
        allD=[[] for _ in NAMES];unseen=[0]*7;admitted=[0]*7;evDiff=bagDiff=sameEvent=eligible=0
        for z in ss:
            t,y,l,r,contest,keys=z;g=[gate(fixed,j,m) for j,m in enumerate(keys)]
            if contest:
                eligible+=1
                for j,m in enumerate(keys):
                    a=fixed[1][j].get(m)
                    if a is None:unseen[j]+=1
                    elif sum(a)>=12:admitted[j]+=1
                if keys[2]>=0 and keys[5]>=0:sameEvent+=1;evDiff+=int(keys[2]!=keys[5])
                bagDiff+=int(g[2]!=g[3])
            ch=[False,True,g[0],g[1],g[2],g[3],g[4],g[5],g[6],gate(fixed,2,keys[2],True),gate(online,2,keys[2]),gate(online,6,keys[6])]
            for j,g in enumerate(ch):allD[j].append(r if g else l)
            update(online,z)
        d=np.array(allD);y=np.array([z[1] for z in ss]);n=len(y);ok=(d==y[None,:]).astype(int)
        rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        yy=y[ix];cnt0=(yy==0).sum(axis=1);cnt1=(yy==1).sum(axis=1);assert min(cnt0)>0 and min(cnt1)>0
        res=[]
        for j,name in enumerate(NAMES):
            def cmp(b):
                diff=ok[j]-ok[b];dd=diff[ix]
                vals=.5*((dd*(yy==0)).sum(axis=1)/cnt0+(dd*(yy==1)).sum(axis=1)/cnt1)
                return dict(delta=float(ba(diff,y)),lower=float(np.sort(vals)[int(.05*len(vals))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((d[j]!=d[b]).sum()))
            res.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsDONOR=cmp(1),vsGLOBAL=cmp(2),vsE1=cmp(3),vsE2=cmp(4),vsBAG=cmp(5),vsLAG=cmp(7),vsHOUR=cmp(8)))
        ideal=np.array([z[4] or z[1]==z[2] for z in ss]);out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=res,eligible=eligible,oracle=float(ba(ideal,y)),diagnostics=dict(unseen=unseen,admitted=admitted,sameEvent=sameEvent,evDiff=evDiff,bagDiff=bagDiff)))
    return dict(train=len(tr),cal=len(cal),calContests=sum(z[4] for z in cs),fixtures=fixtures,prefix=prefix,statePrefix=statePrefix,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
