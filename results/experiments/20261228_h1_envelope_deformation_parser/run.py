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





OPP=[1,0,3,2];REF=[1,0,2,3,4]
def sym(h,l):
    if h==0 or l==0:return 4
    return (0 if l>0 else 2) if h>0 else (3 if l>0 else 1)
def parse(seq,mode):
    n=up=down=0;start=-1;last=None;states=[];tokens=[]
    for i,x in enumerate(seq):
        if not n:start=int(x)
        n+=1;up+=int(x==0);down+=int(x==1)
        close=n==4 if mode=="fixed" else n>=8 or n>=2 and (x!=4 if start==4 else x==OPP[start])
        if close:
            last=(i,start,int(x),int(up>down)-int(up<down),up,down,n);tokens.append(last);n=up=down=0;start=-1
        states.append((last[1],last[2],last[3],int(close),last[6],i-last[0],last[4],last[5]) if last else (0,0,0,0,0,-1,0,0))
    return states,tokens
def run(roots):
    from itertools import product
    fixtures=checks=0
    for tup in product(range(5),repeat=6):
        a=parse(tup,"dyn")[1];b=parse([REF[x] for x in tup],"dyn")[1]
        for j in range(1,7):
            assert parse(tup[:j],"dyn")[1]==[q for q in a if q[0]<j];checks+=1
        assert [(i,REF[s],REF[e],-n,d,u,k) for i,s,e,n,u,d,k in a]==b;fixtures+=1
    affine=0
    for a,b in product([(h,l) for h in range(3) for l in range(h+1)],repeat=2):
        h,l=a;hh,ll=b;s=sym(hh-h,ll-l)
        assert s==sym((2*hh+7)-(2*h+7),(2*ll+7)-(2*l+7))
        assert REF[s]==sym(l-ll,h-hh);affine+=1
    assert parse([0]*8,"dyn")[1][0][6]==8
    assert parse([4,0],"dyn")[1][0][6]==2
    assert parse([0],"dyn")[1]==[]
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)]
    lo,hi=w[:,0],w[:,1]
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    st=[np.zeros((len(ts),8),dtype=int) for _ in range(3)];symbols=np.zeros(len(ts),dtype=int)
    for b,q in zip(edges[:-1],edges[1:]):
        H=hi[b+2:q]-hi[b+1:q-1];L=lo[b+2:q]-lo[b+1:q-1];LL=lo[b+1:q-1]-lo[b:q-2]
        seq=[sym(h,l) for h,l in zip(H,L)];lag=[sym(h,l) for h,l in zip(H,LL)];symbols[b+2:q]=seq
        for j,(mode,v) in enumerate([("dyn",seq),("fixed",seq),("dyn",lag)]):st[j][b+2:q]=parse(v,mode)[0]
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    zst=[q[valid] for q in st];a=zst[0];assert all(np.min(q[:,4])>=2 and np.max(q[:,4])<=8 for q in zst)
    def age(q):return np.where(q[:,5]==0,0,np.where(q[:,5]<=3,1,2))
    def joint(q):return 75*last+15*q[:,0]+3*q[:,1]+q[:,2]+1
    names=["LAST","SYMBOL","NET","AGE","TYPE","JOINT","FIXED","LAGLOW","COUNT"];sizes=[2,10,6,6,50,150,150,150,54]
    x=np.stack([last,5*last+symbols[valid],3*last+a[:,2]+1,3*last+age(a),25*last+5*a[:,0]+a[:,1],*[joint(q) for q in zst],27*last+9*np.minimum(2,a[:,6])+3*np.minimum(2,a[:,7])+a[:,2]+1],axis=1)
    ps=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        p=f[1]/f.sum(axis=0);ps.append(p[x[:,j]])
    ps=np.array(ps);ds=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],emissions=[int(q[sel,3].sum()) for q in zst],mean_lengths=[float(q[sel,4][q[sel,3]==1].mean()) for q in zst],discordance={n:int((x[sel,5]!=x[sel,i]).sum()) for i,n in [(6,"FIXED"),(7,"LAGLOW")]},results=[dict(name=n,support=int(len(set(x[tr,i]))),ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsFIXED=cmp(dd[i],dd[6])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,checks=checks,affineChecks=affine,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
