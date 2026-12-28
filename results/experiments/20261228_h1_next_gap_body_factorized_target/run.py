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




def sign(x):return int(x>0)-int(x<0)
def fields(prev,o,hi,lo,c):
    gap=o-prev;body=c-o;net=c-prev;r=hi-lo
    assert gap+body==net and lo<=min(o,c)<=max(o,c)<=hi
    g=sign(gap)+1;b=sign(body)+1;comp=sign(abs(gap)-abs(body))+1
    # Compare gap to observed candle range, preserving zero as its own state.
    gr=0 if gap==0 else 1 if 4*abs(gap)<=r else 2 if abs(gap)<=r else 3
    return (g,b,comp,gr)
def run(roots):
    from itertools import product
    fixtures=0
    for a,b,c,d,e,f in product((0,1,2),repeat=6):
        j=np.array([[a,b,c],[d,e,f]],float)+.5
        pg=j.sum(axis=0)/j.sum()
        p1=j[1]/j.sum(axis=0)
        assert abs(float(pg@p1)-j[1].sum()/j.sum())<1e-12;fixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,3];sg=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(3,len(ts)-1) if ts[t+1]-ts[t-3]==4*3600]);tt=ts[valid+1];y=sg[valid+1];last=sg[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    a=np.array([fields(int(c[t-1]),*map(int,w[t])) for t in valid])
    lag=np.array([fields(int(c[t-2]),*map(int,w[t-1])) for t in valid])
    g=np.array([sign(abs(int(w[t+1,0])-int(c[t]))-abs(int(c[t+1])-int(w[t+1,0])))+1 for t in valid])
    x=np.stack([last,4*last+a[:,3],36*last+12*a[:,0]+4*a[:,1]+a[:,3],36*last+12*lag[:,0]+4*a[:,1]+lag[:,3]],axis=1)
    sizes=[2,8,72,72]
    def direct(j):
        k=sizes[j];f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        return (f[1]/f.sum(axis=0))[x[:,j]]
    N=np.bincount(y[tr],minlength=2)
    weights=len(tr)/(2*N[y[tr]])
    # Balance TRAIN class masses; no score label used in fitting.
    Q=np.full((2,3,2),.5)
    np.add.at(Q,(last[tr],g[tr],y[tr]),weights)
    pcond=Q[:,:,1]/Q.sum(axis=2)
    def mix(j):
        k=sizes[j];F=np.full((k,3),4/(3*k))
        np.add.at(F,(x[tr,j],g[tr]),weights)
        F/=F.sum(axis=1,keepdims=True)
        pg=F[x[:,j]]
        return (pg*pcond[last]).sum(axis=1),pg
    mixp=[mix(j) for j in range(4)]
    names=["LAST","REL-DIRECT","FULL-DIRECT","LAG-DIRECT","MIX-LAST","MIX-REL","MIX-FULL","MIX-LAG","ORACLE-GROUP"]
    ps=np.array([direct(j) for j in range(4)]+[p for p,pg in mixp]+[pcond[last,g]])
    ds=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        group=[dict(name=names[4+i],top1=float((np.argmax(pg[sel],axis=1)==g[sel]).mean()),balanced_target_nll=ba(-np.log(pg[sel][np.arange(k),g[sel]]))) for i,(_,pg) in enumerate(mixp)]
        out.append(dict(name=name,n=k,classes=[int((z==a0).sum()) for a0 in (0,1)],group_counts=np.bincount(g[sel],minlength=3).tolist(),group_predictions=group,results=[dict(name=n,causal=i<8,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsDIRECT=cmp(dd[i],dd[i-4] if 4<=i<8 else dd[0]),vsMIXLAST=cmp(dd[i],dd[4])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),train_group_counts=np.bincount(g[tr],minlength=3).tolist(),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
