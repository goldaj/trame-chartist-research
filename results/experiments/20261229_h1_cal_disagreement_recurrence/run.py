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




















NAMES=['LAST','COUNT8','LAG7','CLOSELOC','BODY','GAP','WICK','ACTIVITY','RANGE']
KEYS=[2,18,4,18,18,18,18,18,18]
def ba(ok,y):
    return float(.5*(ok[y==0].mean()+ok[y==1].mean()))
def features(z,i):
    a=[]
    for j in range(i-7,i+1):
        c,h,l,o,v=z[j];p,ph,pl,po,pv=z[j-1]
        a.append([int(c>p),int(2*c>h+l),int(c>o),int(o>p),int(min(o,c)-l>h-max(o,c)),int(v>pv),int(h-l>ph-pl)])
    bits=np.array(a,dtype=int);w=bits[-1];s=bits.sum(axis=0)
    return (int(w[0]),int(9*w[0]+s[0]),int(2*w[0]+bits[0,0]),*[int(9*w[k]+s[k]) for k in range(1,7)])
def predict(x,models):
    return np.array([models[j][x[:,j]] for j in range(len(models))],dtype=int)
def oracle(d,y):
    return ba(np.any(d==y,axis=0),y)
def envelope(d,y,j):
    p=d[0]==y;q=d[j]==y
    expected=.5*sum(1-((~p[y==c]).mean()*(~q[y==c]).mean()) for c in (0,1))
    u=oracle(d[[0,j]],y)
    return dict(name=NAMES[j],ba=ba(q,y),oracle=u,excess=u-expected,disagree=int((d[0]!=d[j]).sum()),repairs=int((~p&q).sum()),harms=int((p&~q).sum()),repair_classes=[int((~p&q&(y==c)).sum()) for c in (0,1)],class_totals=[int((y==c).sum()) for c in (0,1)])
def clocks(a,b,t):
    states=[];last=-10**10;by=[-10**10,-10**10];count=0;begin=0
    for i,(u,v,x) in enumerate(zip(a,b,t)):
        if i and x-t[i-1]!=3600:last=-10**10;by=[-10**10,-10**10];count=0;begin=i
        st=[int(i-last<=7),int(i-by[u]<=7),states[i-7][0] if i-begin>=7 else 0,count%2]
        states.append(st)
        if u!=v:last=i;by[u]=i;count+=1
    return np.array(states,dtype=int)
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
            f=features(z,i)
            assert all(0<=v<k for v,k in zip(f,KEYS))
            if i%31==0:assert f==features(z[:i+1],i);prefix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),f))
    def split(lo,hi):
        b=[z for z in bases if lo<=z[0]<hi]
        return np.array([z[1] for z in b]),np.array([z[2] for z in b])
    y,x=split(0,stamp(2018,7));assert len(y)==4215
    cy,cx=split(stamp(2018,7),stamp(2019,1));assert len(cy)==4416
    models=[]
    for j,k in enumerate(KEYS):
        c=np.zeros((2,k));n=np.bincount(y,minlength=2)
        for label in (0,1):c[label]=np.bincount(x[y==label,j],minlength=k)
        assert np.all(c.sum(axis=1)==n)
        p=(c+4/k)/(n[:,None]+4);models.append(p[1]>p[0])
    fixtures=0
    import itertools
    for bits in itertools.product((0,1),repeat=8):
        v=9*bits[-1]+sum(bits)
        assert 0<=v<18 and v%9==sum(bits)
        assert 0<=2*bits[-1]+bits[0]<4
        fixtures+=1
    cd=predict(cx,models)
    env=[envelope(cd,cy,j) for j in range(1,len(NAMES))]
    for n in range(1,11):
        for bits in itertools.product((0,1),repeat=n):
            a=np.arange(n)%2;b=a^np.array(bits);t=np.arange(n)*3600
            s=clocks(a,b,t)
            for i in range(n):
                prev=[j for j in range(i) if a[j]!=b[j]]
                same=[j for j in prev if a[j]==a[i]]
                assert s[i,0]==int(bool(prev) and i-prev[-1]<=7)
                assert s[i,1]==int(bool(same) and i-same[-1]<=7)
                assert s[i,3]==len(prev)%2
                assert np.array_equal(s[i],clocks(a[:i+1],b[:i+1],t[:i+1])[-1])
                fixtures+=1
    assert np.array_equal(clocks([0,0],[1,1],[0,7200])[1],[0,0,0,0]);fixtures+=1
    nc=np.bincount(cy,minlength=2);assert min(nc)>0
    dates=np.array([z[0] for z in bases]);allx=np.array([z[2] for z in bases]);allpred=predict(allx,models)
    allclock=[clocks(allpred[0],allpred[j],dates) for j in range(1,len(NAMES))]
    calmask=(dates>=stamp(2018,7))&(dates<stamp(2019,1));assert calmask.sum()==len(cy)
    cg=[]
    for j in range(1,len(NAMES)):
        st=allclock[j-1][calmask];cells=np.zeros((5,4,2),dtype=np.int64)
        for i in range(len(cy)):
            if cd[0,i]==cd[j,i]:continue
            for k in range(5):
                q=2*cd[0,i]+(st[i,k-1] if k else 0)
                cells[k,q,0]+=1;cells[k,q,1]+=int(nc[1-cy[i]])*(1 if cd[j,i]==cy[i] else -1)
        flags=(cells[:,:,0]>=12)&(cells[:,:,1]>0)
        inv=(cells[1,:,0]>=12)&(cells[1,:,1]<0)
        flags=np.concatenate([flags,inv[None,:]],axis=0)
        cg.append(dict(donor=NAMES[j],cells=cells.tolist(),flags=flags.tolist()))
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        ty,tx=split(lo,hi);assert len(ty)==1335
        raw=predict(tx,models)
        n=len(ty)
        rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
        def cmp(a,b):
            diff=(a==ty).astype(int)-(b==ty).astype(int);dd=diff[ix]
            vals=.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1)
            return dict(delta=ba(diff,ty),lower=float(np.sort(vals)[50]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
        routers=[]
        mask=(dates>=lo)&(dates<hi);assert mask.sum()==n
        for j,g in enumerate(cg,1):
            flags=np.array(g["flags"],dtype=bool)
            st=allclock[j-1][mask]
            d=[]
            for idx in range(6):
                cell=2*raw[0]+(0 if idx==0 else st[:,0 if idx==5 else idx-1])
                d.append(np.where(flags[idx,cell],raw[j],raw[0]))
            scores=[]
            for idx,name in enumerate(["POOL","FAST","SAME","LAG","PARITY","INVERSE"]):
                v=d[idx]
                scores.append(dict(name=name,ba=ba(v==ty,ty),vsLAST=cmp(v,raw[0]),vsDONOR=cmp(v,raw[j]),vsPOOL=cmp(v,d[0]),vsLAG=cmp(v,d[3]),vsPARITY=cmp(v,d[4]),activeStates=int(flags[idx].sum())))
            dis=raw[0]!=raw[j]
            routers.append(dict(donor=NAMES[j],states=[int(((st[:,0]!=st[:,k])&dis).sum()) for k in (1,2,3)],scores=scores))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,heads=[dict(name=NAMES[j],ba=ba(raw[j]==ty,ty)) for j in range(len(NAMES))],pairs=[envelope(raw,ty,j) for j in range(1,len(raw))],routers=routers))
    return dict(train=len(y),cal=len(cy),calPairs=env,calGates=cg,fixtures=fixtures,prefix=prefix,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
