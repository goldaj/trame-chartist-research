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
import csv, io, zipfile
MONTHS=['2019-08','2019-09','2019-11','2019-12']
MH=["367c5ece72129de80347c34bbd24e6f5f868711ce66b0a830c6945c4259e7d33","6bed8bcf250caedf243cd890cdffd93b6266e7f3007a8bb7e6d13b95a15645f1","6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7","bb30eef0f17336dccac395b3ff60df077160548485a3230c6fe62387f48fc79a"]
def phase(a):
    a=np.asarray(a[:59]);return float(a[-1,1]) if a[:,2].sum()>0 else None
def read(roots):
    cd={};minu={};counts=[]
    for i,m in enumerate(MONTHS):
        y,mo=map(int,m.split("-"));start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        raw=(Path(roots[0])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==HASHES[m];d=json.loads(raw)["data"];assert d["pair"]=="BTC/USD" and len(d["ohlc"])==n
        for j,r in enumerate(d["ohlc"]):
            t=int(r["timestamp"]);assert t==start+j*3600;cd[t]=(float(r["close"]),float(r["volume"]));assert math.isfinite(cd[t][0]) and cd[t][0]>0 and math.isfinite(cd[t][1]) and cd[t][1]>=0
        path=Path(roots[1+(i>=2)])/f"BTCUSDT-1m-{m}.zip";raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==MH[i]
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            csvname=z.namelist();assert len(csvname)==1
            q={};k=0;lastts=-1
            with z.open(csvname[0]) as f:
                for r in csv.reader(io.TextIOWrapper(f)):
                    assert len(r)==12
                    ts=int(r[0]);assert start*1000<=ts<(start+n*3600)*1000 and ts%60000==0 and ts>lastts and int(r[6])==ts+59999;lastts=ts
                    o,c,v,b,h,l=map(float,(r[1],r[4],r[5],r[7],r[2],r[3]))
                    assert all(map(math.isfinite,(o,c,v,b,h,l))) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0 and b>=0
                    t=(ts//3600000)*3600;minute=(ts//60000)%60;q.setdefault(t,{})[minute]=[o,c,v,b,h,l];k+=1
            for j in range(n):
                t=start+j*3600;u=q.get(t,{})
                minu[t]=phase([u[k] for k in range(59)]+[[1,1,1,0,1,1]]) if all(k in u for k in range(59)) else None
            counts.append(k)
    return cd,minu,counts
import itertools
def features(d,t):
    c=d[:,0];v=d[:,1];r=math.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]));m=float(np.median(h));mv=float(np.median(v[t-30:t]))
    if m<=0 or np.min(v[t-30:t+1])<=0:return None
    r3=math.log(c[t]/c[t-3]);ratio=abs(r)/m;vol=math.log(v[t]/mv)
    return [int(r>0),int(r3>0),int(ratio>=1),int(v[t]>=mv)],[r,r3,math.log1p(ratio),vol]
def scale(x,z):
    mu=x.mean(axis=0);sd=x.std(axis=0);sd[sd==0]=1
    return np.clip((x-mu)/sd,-5,5),np.clip((z-mu)/sd,-5,5)
def design(x,quad):
    if quad:x=np.column_stack([x]+[x[:,i]*x[:,j] for i,j in itertools.combinations(range(x.shape[1]),2)])
    return np.column_stack([np.ones(len(x)),x])
def sigmoid(a):return 1/(1+np.exp(-np.clip(a,-40,40)))
def logistic(x,z,y,quad=False):
    x,z=scale(x,z);x=design(x,quad);z=design(z,quad);w=np.zeros(x.shape[1]);reg=np.ones(len(w))*.01;reg[0]=0
    def loss(w):
        a=x@w;return float(np.mean(np.logaddexp(0,a)-y*a)+.5*np.sum(reg*w*w))
    steps=0
    for _ in range(25):
        p=sigmoid(x@w);g=x.T@(p-y)/len(y)+reg*w
        if np.max(np.abs(g))<1e-8:break
        H=x.T@(x*(p*(1-p))[:,None])/len(y)+np.diag(reg);step=np.linalg.solve(H,g);old=loss(w);alpha=1.
        while loss(w-alpha*step)>old+1e-14:
            alpha*=.5;assert alpha>1e-10
        w=w-alpha*step;assert loss(w)<=old+1e-12;steps+=1
    return sigmoid(z@w),steps
def met(y,p,prior):
    decision=p>prior;n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(decision==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(decision==y)),"brier":float(np.mean((p-y)**2)),"logloss":float(np.mean(-y*np.log(p)-(1-y)*np.log1p(-p)))}
def basis(q,i):
    a=q[i]-np.median(q[i-24:i]);return np.array([a,q[i]-q[i-1],int(a>1e-12)])
def pack(d,other):
    f=features(d,len(d)-1)
    if f is None:return None
    local=np.r_[f[1],f[0][0]];q=np.log(other/d[:,0]);a=basis(q,len(q)-1);b=basis(q,len(q)-8);rank=float(np.mean(q[-25:-1]<=q[-1]))
    return f[0][0],[local,np.r_[local,a],np.r_[local,rank],np.r_[local,b],a]
def run(roots):
    cd,mn,counts=read(roots);c=np.array([[float(1+i**2),float(i+1)] for i in range(33)]);v=c[:,0]*np.linspace(1.,1.01,33);f=pack(c,v);g=pack(c,v*2);assert all(np.allclose(x,y) for x,y in zip(f[1],g[1]))
    zz=np.arange(12,dtype=float).reshape(6,2);u=scale(zz,zz)[0];assert np.array_equal(u,scale(zz,zz*100)[0]);logistic(zz,zz,np.array([0,1,0,1,0,1]))
    rows=[];missing=0
    for t in sorted(cd):
        if t+3600 not in cd or any(t-i*3600 not in cd or mn.get(t-i*3600) is None for i in range(33)):missing+=1;continue
        dates=[t-i*3600 for i in reversed(range(33))];d=np.array([cd[j] for j in dates]);other=np.array([mn[j] for j in dates]);f=pack(d,other)
        if f is None:missing+=1;continue
        rows.append((t,int(cd[t+3600][0]>cd[t][0]),f))
    cut=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=[r for r in rows if r[0]<cut];te=[r for r in rows if r[0]>=cut];state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    segments=np.split(np.arange(len(te)),[i for i in range(1,len(te)) if te[i][0]-te[i-1][0]!=3600])
    samples=[]
    for _ in range(1000):
        s=[]
        for seg in segments:
            w=[];n=len(seg)
            while len(w)<n:
                a=int(rand()*n);w.extend(seg[(a+np.arange(24))%n].tolist())
            s.extend(w[:n])
        samples.append(s)
    ix=np.array(samples,dtype=np.int32);tb=np.array([r[2][0] for r in tr]);eb=np.array([r[2][0] for r in te]);y=np.array([r[1] for r in tr]);ev=np.array([r[1] for r in te]);month=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).month for r in te]);prior=float(y.mean());yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
    n=np.bincount(tb,minlength=2);w=np.bincount(tb,weights=y,minlength=2);last=np.where(n[eb]>=20,((w+1)/(n+2))[eb],prior);probs=[last];steps=[]
    for j in range(5):
        a=np.array([r[2][1][j] for r in tr]);b=np.array([r[2][1][j] for r in te]);p,it=logistic(a,b,y);probs.append(p);steps.append(it)
    names=["LAST","LOCAL","BASIS","BASIS-RANK","LAG","BASIS-ONLY"];result=[]
    for j,p in enumerate(probs):
        m=met(ev,p,prior);v=p>prior;vs={}
        for bi in [0,1]:
            bp=probs[bi]>prior;d0=(v==ev).astype(int)-(bp==ev).astype(int);delta=d0[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            vs[names[bi]]={"delta":m["ba"]-met(ev,probs[bi],prior)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d0==1).sum()),"harms":int((d0==-1).sum()),"flips":int((v!=bp).sum())}
        result.append({"name":names[j],"scores":m,"months":[met(ev[month==k],p[month==k],prior) for k in (11,12)],"vs":vs})
    return {"fixtures":"PASS","train_dates":len(tr),"dev_dates":len(te),"excluded_gap_warmup_or_volume":missing,"dev_segments":[len(s) for s in segments],"minute_counts":counts,"iterations":steps,"m1_hashes":dict(zip(MONTHS,MH)),"h1_hashes":{m:HASHES[m] for m in MONTHS},"results":result}
if __name__=="__main__":
    assert len(sys.argv)==4
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

