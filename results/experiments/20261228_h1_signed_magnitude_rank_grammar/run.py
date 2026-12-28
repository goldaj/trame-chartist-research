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
            rows[t]=(lo,hi,c,v)
    return rows




from itertools import product
def sign(x):return int(x>0)-int(x<0)
def median(a):
    b=sorted(a);n=len(b);return (b[(n-1)//2]+b[n//2])/2
def fields(w):
    up=[float(x) for x in w if x>0];dn=[-float(x) for x in w if x<0];p=sum(sign(a-b) for a in up for b in dn)
    return (sign(len(up)-len(dn)),sign(sum(w)),sign(max(up)-max(dn)) if up and dn else 0,sign(median(up)-median(dn)) if up and dn else 0,sign(p),int(bool(up and dn)))
def rotate(w):
    b=[abs(x) for x in w if x!=0]
    if not b:return w[:]
    b=b[-1:]+b[:-1];j=iter(b)
    return [0 if x==0 else sign(float(x))*next(j) for x in w]
def fixture():
    fixtures=netdiff=meddiff=rotDiff=0
    for tup in product(range(-2,3),repeat=6):
        w=list(tup);a=fields(w);b=fields(w[::-1]);z=fields([-x for x in w]);r=rotate(w)
        assert a==b and z==tuple(-x for x in a[:5])+(a[5],) and a==fields([3*x for x in w])
        assert list(map(sign,w))==list(map(sign,r)) and sorted(map(abs,w))==sorted(map(abs,r))
        netdiff+=a[1]!=a[4];meddiff+=a[3]!=a[4];rotDiff+=a[4]!=fields(r)[4];fixtures+=1
    return fixtures,netdiff,meddiff,rotDiff
def run(roots):
    fixtures,netdiff,meddiff,rotDiff=fixture();assert (fixtures,netdiff,meddiff,rotDiff)==(15625,7642,2760,7336)
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)]
    r=np.r_[0,np.log(c[1:]/c[:-1])]
    valid=np.array([t for t in range(18,len(ts)-1) if ts[t+1]-ts[t-18]==19*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    def key(t):
        w=r[t-15:t+1].tolist();f=fields(w);rot=fields(rotate(w));lag=fields(r[t-16:t].tolist());x=u[t]
        return [x,3*x+f[0]+1,3*x+f[1]+1,3*x+f[2]+1,3*x+f[3]+1,3*x+f[4]+1,9*x+3*(f[0]+1)+f[4]+1,3*x+rot[4]+1,3*x+lag[4]+1,f[5]]
    F=np.array([key(t) for t in valid]);x=F[:,:9]
    names=["LAST","COUNT","NET","MAX","MED","PAIR","JOINT","ROT","LAG"];sizes=[2,6,6,6,6,6,18,6,6]
    ps=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        p0=f[1]/f.sum(axis=0);ps.append(p0[x[:,j]])
    ps=np.array(ps);ds=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        h=F[sel]
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],pair_vs_net=int((h[:,5]!=h[:,2]).sum()),pair_vs_med=int((h[:,5]!=h[:,4]).sum()),pair_vs_rot=int((h[:,5]!=h[:,7]).sum()),pair_vs_lag=int((h[:,5]!=h[:,8]).sum()),without_cross=int((h[:,9]==0).sum()),results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),support=int(len(set(x[tr,i]))),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsCOUNT=cmp(dd[i],dd[1]),vsNET=cmp(dd[i],dd[2]),vsROT=cmp(dd[i],dd[7]),vsLAG=cmp(dd[i],dd[8])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,netdiff=netdiff,meddiff=meddiff,rotDiff=rotDiff,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
