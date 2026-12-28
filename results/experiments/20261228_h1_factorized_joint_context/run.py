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





from itertools import product,combinations
def tab(a,b):
    f=np.bincount(2*a+b,minlength=4).reshape(2,2)+.5;return f/f.sum()
def mi(a,b):
    p=tab(a,b);return float(np.sum(p*np.log(p/(p.sum(axis=0)[None,:]*p.sum(axis=1)[:,None]))))
def tree(x,y,last):
    edges=[]
    for a,b in combinations(range(x.shape[1]),2):
        score=np.mean([mi(x[(y==c)&(last==l),a],x[(y==c)&(last==l),b]) for c,l in product((0,1),repeat=2)])
        edges.append((-score,a,b))
    # Kruskal + root at 0.
    sets=list(range(x.shape[1]));adj=[[] for _ in sets]
    def root(a):
        while sets[a]!=a:a=sets[a]
        return a
    for _,a,b in sorted(edges):
        ra,rb=root(a),root(b)
        if ra!=rb:sets[ra]=rb;adj[a].append(b);adj[b].append(a)
    par={0:None};todo=[0]
    while todo:
        a=todo.pop(0)
        for b in sorted(adj[a]):
            if b not in par:par[b]=a;todo.append(b)
    assert len(par)==x.shape[1] and sum(map(len,adj))==2*(len(par)-1);return par
def fit(x,y,last,parents):
    # Dict (Y,L,node) -> conditional table parent value, node value
    m={}
    for c,l in product((0,1),repeat=2):
        a=x[(y==c)&(last==l)]
        for node,pa in parents.items():
            if pa is None:
                p=np.bincount(a[:,node],minlength=2)+.5;p=p/p.sum();m[c,l,node]=p[None,:]
            else:
                p=np.bincount(2*a[:,pa]+a[:,node],minlength=4).reshape(2,2)+.5;m[c,l,node]=p/p.sum(axis=1,keepdims=True)
    return m
def ll(z,c,l,m,parents,rev=False):
    a=np.zeros(len(z))
    for node in sorted(parents,reverse=rev):
        pa=parents[node];row=0 if pa is None else z[:,pa];a+=np.log(m[c,l,node][row,z[:,node]])
    return a
def normalization(m,parents,n):
    z=np.array(list(product((0,1),repeat=n)),dtype=int);checks=0
    for c,l in product((0,1),repeat=2):
        a=ll(z,c,l,m,parents);b=ll(z,c,l,m,parents,True)
        assert abs(np.exp(a).sum()-1)<1e-10 and np.allclose(a,b,rtol=0,atol=1e-10);checks+=len(z)
    return checks
def duplicate_fixture():
    # One shared bit copied to second column, factor product duplicates evidence.
    a=np.array([0]*20+[1]*80+[0]*80+[1]*20);y=np.array([0]*100+[1]*100);l=np.zeros(200,dtype=int);x=np.stack([a,a],axis=1)
    nb={0:None,1:None};ch={0:None,1:0};m=fit(x,y,l,nb);q=fit(x,y,l,ch);z=np.array([[1,1]])
    nbodds=abs(float(ll(z,0,0,m,nb)[0]-ll(z,1,0,m,nb)[0]));chodds=abs(float(ll(z,0,0,q,ch)[0]-ll(z,1,0,q,ch)[0]))
    assert nbodds>chodds;return dict(nb_abs_logodds=nbodds,chain_abs_logodds=chodds)
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);low,high,c,vol=w.T
    r=np.r_[0,np.log(c[1:]/c[:-1])];amp=np.abs(r);rngv=np.log(high/low);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(33,len(ts)-1) if ts[t+1]-ts[t-33]==34*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    def key(t):
        a=int(amp[t]>np.median(amp[t-32:t]));v=int(vol[t]>np.median(vol[t-32:t]));g=int(rngv[t]>np.median(rngv[t-32:t]));p=int(c[t]>(high[t]+low[t])/2)
        return [*u[t-7:t],a,v,g,p]
    x=np.array([key(t) for t in valid],dtype=int)
    rawbase=np.stack([np.bincount(last[tr[y[tr]==c]],minlength=2) for c in (0,1)])
    f=rawbase+.5;f/=f.sum(axis=1,keepdims=True)
    base=f[1,last]/f[:,last].sum(axis=0);rawdec=rawbase[1]*rawbase[0].sum()>rawbase[0]*rawbase[1].sum();assert np.array_equal(base>.5,rawdec[last])
    lookup=((x[:,:7]@(2**np.arange(6,-1,-1))*2+last)*16+x[:,7:]@(2**np.arange(3,-1,-1))).astype(int)
    z=np.stack([np.bincount(lookup[tr[y[tr]==c]],minlength=4096) for c in (0,1)])
    delta=z[1]*z[0].sum()-z[0]*z[1].sum();lookup_dec=np.where(delta==0,rawdec[np.arange(4096)//16%2],delta>0)[lookup]
    pars=[{i:None for i in range(7)},{i:None for i in range(7,11)},{i:None for i in range(11)},{i:i-1 if i else None for i in range(11)},tree(x[tr],y[tr],last[tr])]
    names=["LAST","NB-SIGN","NB-CANDLE","NB-ALL","CHAIN-ALL","TREE-ALL","LOOKUP"];ps=[base];checks=0
    for p in pars:
        m=fit(x[tr],y[tr],last[tr],p);checks+=normalization(m,p,11) if len(p)==11 else 0
        # For subset models verify summing over all active bits (not duplicates).
        if len(p)<11:
            active=sorted(p);z0=np.zeros((2**len(p),11),dtype=int);z0[:,active]=np.array(list(product((0,1),repeat=len(p))))
            for c,l in product((0,1),repeat=2):assert abs(np.exp(ll(z0,c,l,m,p)).sum()-1)<1e-10;checks+=len(z0)
        log=np.zeros((2,len(y)))
        for c,l in product((0,1),repeat=2):
            z0=last==l;log[c,z0]=np.log(f[c,l])+ll(x[z0],c,l,m,p)
        ps.append(1/(1+np.exp(log[0]-log[1])))
    ps=np.array(ps);ds=np.vstack([ps>.5,lookup_dec]);out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,ps[i,sel],1-ps[i,sel]))) if i<6 else None,vsLAST=cmp(dd[i],dd[0]),vsLOOKUP=cmp(dd[i],dd[6])) for i,n in enumerate(names)]))
    return dict(normalization_checks=checks,duplicate_fixture=duplicate_fixture(),tree_edges=len(pars[-1])-1,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
