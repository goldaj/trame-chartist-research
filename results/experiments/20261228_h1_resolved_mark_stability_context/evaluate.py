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
            from decimal import Decimal
            vals=[Decimal(str(z[k]))*100_000_000 for k in ("open","high","low","close")]
            assert all(v==v.to_integral_value() for v in vals)
            rows[t]=tuple(int(v) for v in vals)
    return rows





def mark(a,b):
    o,h,l,c=a;on,hn,ln,cn=b
    y=int(cn>c);return (int(y==int(2*cn>h+l)),int(y==int(hn+ln>2*c)),int(y==int(hn+ln>h+l)))
def fixture():
    from itertools import product
    count=0;disagree=0
    candles=[(o,h,l,c) for o,h,l,c in product(range(1,5),repeat=4) if l<=min(o,c)<=max(o,c)<=h]
    for r in candles:
        for q in candles:
            a=mark(r,q);p=tuple(3*z+5 for z in r);k=tuple(3*z+5 for z in q)
            assert a==mark(p,k);count+=1;disagree+=int(a[0]!=a[1])
    assert count==2500 and disagree>0
    return count,disagree
def fit(x,y,k):
    f=[]
    for z in (0,1):
        v=np.bincount(x[y==z],minlength=k)+4/k;f.append(v/v.sum())
    return f[1]/(f[0]+f[1])
def run(roots):
    fixtures=fixture();rows=read(roots);ts=np.array(sorted(rows));a=np.array([rows[t] for t in ts]);c=a[:,3]
    valid=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[valid+1];y=(c[valid+1]>c[valid]).astype(int);last=(c[valid]>c[valid-1]).astype(int)
    body=(a[valid,3]>a[valid,0]).astype(int)
    rich=8*last+4*body+2*(2*a[valid,3]>a[valid,1]+a[valid,2])+(c[valid]>c[valid-3])
    cur=np.asarray([mark(a[t-1],a[t]) for t in valid]);lag=np.asarray([mark(a[t-2],a[t-1]) for t in valid]);aa,bb,cc=cur.T
    mask=4*aa+2*bb+cc;cnt=cur.sum(axis=1);lagmask=4*lag[:,0]+2*lag[:,1]+lag[:,2];lagcnt=lag.sum(axis=1)
    names=["LAST","START","ARRIVE","JOINT","COUNT","LAG-JOINT","LAG-COUNT","RICH","RICH-COUNT","RICH-LAG-COUNT","BODY"]
    xs=[last,2*last+aa,2*last+bb,8*last+mask,4*last+cnt,8*last+lagmask,4*last+lagcnt,rich,4*rich+cnt,4*rich+lagcnt,2*last+body]
    sizes=[2,4,4,16,8,16,8,16,64,64,4]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600) and len(tr)==8740
    ps=np.asarray([fit(x[tr],y[tr],k)[x] for x,k in zip(xs,sizes)]);ds=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600) and k==1444
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a0).sum()) for a0 in (0,1)],count_hist=np.bincount(cnt[sel],minlength=4).tolist(),start_arrive_diff=int((aa[sel]!=bb[sel]).sum()),lagmask_diff=int((mask[sel]!=lagmask[sel]).sum()),results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsRICH=cmp(dd[i],dd[7]),vsLAGJOINT=cmp(dd[i],dd[5]),vsLAGCOUNT=cmp(dd[i],dd[6]),vsRICHLAGCOUNT=cmp(dd[i],dd[9]),vsBODY=cmp(dd[i],dd[10])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
