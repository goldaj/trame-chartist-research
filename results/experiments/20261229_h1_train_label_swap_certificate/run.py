"""H1 transport of exact TRAIN label-swap certificate, no CAL gate."""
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




















NAMES=['LAST','COUNT8','NET','E','E+NET','AGE','E-LAG7','E-REVERSE','E-ROT','E-ABS']
KEYS=[2,18,6,6,18,6,6,6,6,4]
def ba(ok,y):
    return float(.5*(ok[y==0].mean()+ok[y==1].mean()))
def cmp3(a,b):return 2 if a>b else 0 if a<b else 1
def ex(z):
    u=d=ui=uj=di=dj=mi=ma=0
    for j in range(1,len(z)):
        a,b=z[j]-z[mi],z[ma]-z[j]
        if a>u or (a==u and a>0 and (mi,j)<(ui,uj)):u,ui,uj=a,mi,j
        if b>d or (b==d and b>0 and (ma,j)<(di,dj)):d,di,dj=b,ma,j
        if z[j]<z[mi]:mi=j
        if z[j]>z[ma]:ma=j
    return u,d,ui,uj,di,dj
def brute(z):
    u=d=ui=uj=di=dj=0
    for i in range(len(z)):
        for j in range(i+1,len(z)):
            x=z[j]-z[i]
            if x>u:u,ui,uj=x,i,j
            if -x>d:d,di,dj=-x,i,j
    return u,d,ui,uj,di,dj
def e(z):
    u,d,*_=ex(z);return cmp3(u,d)
def features(rs,i):
    z=[x[0] for x in rs[i-8:i+1]]
    s=int(z[-1]>z[-2]);bits=sum(z[j]>z[j-1] for j in range(1,9))
    u,d,ui,uj,di,dj=ex(z); t=cmp3(u,d);net=cmp3(z[-1],z[0])
    age=1 if t==1 else 2 if (uj if t==2 else dj)>=5 else 0
    lag=e([x[0] for x in rs[i-15:i-6]])
    rot=e(z[3:]+z[:3]);absval=int(u+d>0 and 2*abs(u-d)>=u+d)
    return (s,9*s+bits,3*s+net,3*s+t,9*s+3*t+net,3*s+age,3*s+lag,3*s+e(z[::-1]),3*s+rot,2*s+absval)
def bounds(c0,c1,n0,n1,k,B):
    D=k*(c1*(n0+4)-c0*(n1+4))+4*(n0-n1)
    step=k*(n0+n1+8)
    return D-step*min(B,c1,n0-c0),D+step*min(B,c0,n1-c1),D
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
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),f,features(z,i-7)))
    def split(lo,hi):
        b=[z for z in bases if lo<=z[0]<hi]
        return np.array([z[1] for z in b]),np.array([z[2] for z in b])
    y,x=split(0,stamp(2018,7));assert len(y)==4215
    cy,cx=split(stamp(2018,7),stamp(2019,1));assert len(cy)==4416
    models=[];certs=[]
    for j,k in enumerate(KEYS):
        c=np.zeros((2,k));n=np.bincount(y,minlength=2)
        for label in (0,1):c[label]=np.bincount(x[y==label,j],minlength=k)
        assert np.all(c.sum(axis=1)==n)
        p=(c+4/k)/(n[:,None]+4);models.append(p[1]>p[0])
        a=c.astype(int);n0,n1=map(int,n);g=[]
        for B in (1,2):
            b=[bounds(int(a[0,i]),int(a[1,i]),n0,n1,k,B) for i in range(k)]
            assert all((D>0)==models[-1][i] for i,(l,h,D) in enumerate(b))
            cert=np.array([(l>0)==(h>0) for l,h,D in b]);q=int(cert.sum())
            order=sorted(range(k),key=lambda i:(-int(a[:,i].sum()),i));chosen=set(order[:q])
            support=np.array([i in chosen for i in range(k)]);assert cert.sum()==support.sum()
            g.append((cert,support))
        assert np.all(~g[1][0]|g[0][0]);certs.append(g)
    fixtures=0
    import itertools
    for z in itertools.product(range(3),repeat=9):
        a=ex(z);assert a==brute(z) and a==ex([v+100 for v in z]);b=ex(z[::-1]);assert b[:2]==a[:2][::-1] and e([-v for v in z])==2-e(z)
        fixtures+=1
    swapFixtures=0
    for n0 in range(7):
      for n1 in range(7):
       for c0 in range(n0+1):
        for c1 in range(n1+1):
         for k in (2,6,18):
          for B in (1,2):
           vals={c0}
           for _ in range(B):
            nxt=set(vals)
            for x0 in vals:
             x1=c0+c1-x0
             if x1>0 and n0>x0:nxt.add(x0+1)
             if x0>0 and n1>x1:nxt.add(x0-1)
            vals=nxt
           ds=[bounds(x0,c0+c1-x0,n0,n1,k,0)[2] for x0 in vals]
           a=bounds(c0,c1,n0,n1,k,B);b=bounds(c1,c0,n1,n0,k,B)
           assert a[:2]==(min(ds),max(ds)) and a[:2]==(-b[1],-b[0]);swapFixtures+=1
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        ty,tx=split(lo,hi);assert len(ty)==1335
        raw=np.array([models[j][tx[:,j]] for j in range(len(models))],dtype=int)
        lagx=np.array([z[3] for z in bases if lo<=z[0]<hi]);assert lagx.shape==tx.shape
        n=len(ty)
        rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
        def cmp(a,b):
            diff=(a==ty).astype(int)-(b==ty).astype(int);dd=diff[ix]
            vals=.5*((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1)
            return dict(delta=ba(diff,ty),lower=float(np.sort(vals)[50]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
        assert np.array_equal(raw[3],raw[7])
        scores=[]
        for j,name in enumerate(NAMES):
            v=raw[j]
            scores.append(dict(name=name,ba=ba(v==ty,ty),vsLAST=cmp(v,raw[0]),vsCOUNT=cmp(v,raw[1]),vsNET=cmp(v,raw[2]),vsE=cmp(v,raw[3]),vsLAG=cmp(v,raw[6]),vsROT=cmp(v,raw[8])))
        diag=dict(netE=int((tx[:,2]!=tx[:,3]).sum()),lagE=int((tx[:,6]!=tx[:,3]).sum()),rotE=int((tx[:,8]!=tx[:,3]).sum()),distinct=len(set(tuple(v) for v in raw)),ageCounts=np.bincount(tx[:,5]%3,minlength=3).tolist())
        support=[dict(name=name,train=len(set(x[:,j])),test=len(set(tx[:,j])),unseen=int((~np.isin(tx[:,j],np.unique(x[:,j]))).sum())) for j,name in enumerate(NAMES)]
        routers=[]
        for j in range(1,len(NAMES)):
            ds=[];rdiag=[];ns=[]
            for B,(cert,sup) in enumerate(certs[j],1):
                masks=[cert[tx[:,j]],sup[tx[:,j]],cert[lagx[:,j]],~cert[tx[:,j]]]
                ds.extend([np.where(mask,raw[j],raw[0]) for mask in masks])
                rdiag.append(dict(certStates=int(cert.sum()),supportMaskDiff=int((cert!=sup).sum()),active=[int((mask&(raw[j]!=raw[0])).sum()) for mask in masks],codesDiff=int((masks[0]!=masks[1]).sum())))
                ns.extend([w+str(B) for w in ("CERT","SUPPORT","LAG","INVERSE")])
            rs=[]
            for z,(name,v) in enumerate(zip(ns,ds)):
                st=(z//4)*4
                rs.append(dict(name=name,ba=ba(v==ty,ty),vsLAST=cmp(v,raw[0]),vsDONOR=cmp(v,raw[j]),vsSUPPORT=cmp(v,ds[st+1]),vsLAG=cmp(v,ds[st+2]),vsINVERSE=cmp(v,ds[st+3])))
            routers.append(dict(donor=NAMES[j],diag=rdiag,scores=rs))
        out.append(dict(routers=routers,window=['2019AugSep','2019NovDec'][k],n=n,scores=scores,diag=diag,support=support))
    return dict(train=len(y),cal=len(cy),fixtures=fixtures,swapFixtures=swapFixtures,prefix=prefix,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
