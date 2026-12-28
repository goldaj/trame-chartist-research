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



def norm(x):
    s=sum(x);return [v/s for v in x]
def init(k,s):
    B=[[],[]]
    for i in range(k):
        d=i if k==2 else i//2;a=i%2 if k==4 else 0
        B[0].append((2 if d==0 else 1) if s==0 else ((3 if d==0 else 1) if k==2 else (2 if a==0 else 1)))
        B[1].append((2 if d==1 else 1) if s==0 else ((3 if d==1 else 1) if k==2 else (2 if a==1 else 1)))
    return [.5,.5],[[.9,.1],[.1,.9]] if s==0 else [[.7,.3],[.3,.7]],list(map(norm,B))
def forward(seq,m):
    pi,T,B=m;aa=[];sc=[];x,y=pi
    for t,z in enumerate(seq):
        if t:x,y=x*T[0][0]+y*T[1][0],x*T[0][1]+y*T[1][1]
        x*=B[0][z];y*=B[1][z];q=x+y;x/=q;y/=q;aa.append((x,y));sc.append(q)
    return aa,sc
def fit(seq,k,s):
    m=init(k,s);n=len(seq)
    for it in range(30):
        pi,T,B=m;a,sc=forward(seq,m);b=[(1.,1.)]*n
        for t in range(n-2,-1,-1):
            z=seq[t+1];x=b[t+1][0]*B[0][z];y=b[t+1][1]*B[1][z];b[t]=((T[0][0]*x+T[0][1]*y)/sc[t+1],(T[1][0]*x+T[1][1]*y)/sc[t+1])
        newT=[[.5,.5],[.5,.5]];newB=[[.5]*k for _ in range(2)];p=norm([a[0][0]*b[0][0],a[0][1]*b[0][1]])
        for t,z in enumerate(seq):
            g=norm([a[t][0]*b[t][0],a[t][1]*b[t][1]]);newB[0][z]+=g[0];newB[1][z]+=g[1]
            if t<n-1:
                z=seq[t+1];x=b[t+1][0]*B[0][z];y=b[t+1][1]*B[1][z];q=norm([a[t][0]*T[0][0]*x,a[t][0]*T[0][1]*y,a[t][1]*T[1][0]*x,a[t][1]*T[1][1]*y])
                newT[0][0]+=q[0];newT[0][1]+=q[1];newT[1][0]+=q[2];newT[1][1]+=q[3]
        m=p,[norm(q) for q in newT],[norm(q) for q in newB]
        assert all(abs(sum(q)-1)<1e-12 for q in m[1]+m[2])
    return m
def predict(warm,seq,m,k,prior):
    pi,T,B=m;x,y=forward(warm,m)[0][-1];out=[]
    for z in seq:
        x,y=x*T[0][0]+y*T[1][0],x*T[0][1]+y*T[1][1]
        p=x*(B[0][1] if k==2 else sum(B[0][2:]))+y*(B[1][1] if k==2 else sum(B[1][2:]))
        a=p/prior;b=(1-p)/(1-prior);out.append(a/(a+b));x*=B[0][z];y*=B[1][z];s=x+y;x/=s;y/=s
    return np.array(out)
def run(roots):
    from itertools import product
    fixtures=0
    for k in (2,4):
        for s in (0,1):
            m=init(k,s);pi,T,B=m
            for seq in product(range(k),repeat=4):
                z=0.
                for h in product((0,1),repeat=4):
                    w=pi[h[0]]*B[h[0]][seq[0]]
                    for t in range(1,4):w*=T[h[t-1]][h[t]]*B[h[t]][seq[t]]
                    z+=w
                assert abs(z-math.prod(forward(seq,m)[1]))<1e-12;fixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)];rr=np.r_[0.,np.abs(np.log(c[1:]/c[:-1]))]
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    median=np.median(rr[valid[tr]+1]);prior=(int(y[tr].sum())+.5)/(len(tr)+1)
    em=2*u+(rr>median).astype(int);lastem=em[valid]
    names=["LAST","IID","OBS-JOINT","HMM-SIGN-A","HMM-SIGN-B","HMM-JOINT-A","HMM-JOINT-B"]
    def lookup(x,k):
        f=np.stack([np.bincount(x[tr[y[tr]==cls]],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        return (f[1]/f.sum(axis=0))[x]
    base=[lookup(last,2),np.full(len(y),.5),lookup(lastem,4)];models=[];loss=[]
    for k,s in [(2,0),(2,1),(4,0),(4,1)]:
        src=u if k==2 else em;seq=src[valid[tr]+1].tolist();m=fit(seq,k,s);models.append((k,m));loss.append(-sum(map(math.log,forward(seq,m)[1]))/len(seq))
    out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        first=valid[sel][0];pp=[q[sel] for q in base]
        for alphabet,m in models:
            src=u if alphabet==2 else em;warm=src[first-9:first+1].tolist();seq=src[valid[sel]+1].tolist()
            p=predict(warm,seq,m,alphabet,prior);change=seq.copy();change[0]=(change[0]+1)%alphabet;q=predict(warm,change,m,alphabet,prior);assert p[0]==q[0]
            change=seq.copy();change[-1]=(change[-1]+1)%alphabet;q=predict(warm,change,m,alphabet,prior);assert np.array_equal(p,q);pp.append(p)
        pp=np.array(pp);dd=pp>.5
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsJOINT=cmp(dd[i],dd[2])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),train_emission_nll=loss,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
