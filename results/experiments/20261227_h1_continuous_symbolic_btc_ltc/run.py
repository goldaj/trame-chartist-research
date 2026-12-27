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
MONTHS=["2019-08","2019-09","2019-11","2019-12"]
H={"BTC":{m:HASHES[m] for m in MONTHS},"LTC":dict(zip(MONTHS,["baa0f06a3a36976f0e9a54809f30460cffdabb6df4974d21bedb522cdaf9023b","36dd5d174dc1b58ecfbb657b2d7e559b5498fa2da63a094b5447e8d4e6306dac","0059645573760d4b0abf8f996dadfa2e7d61cc87d1a81cef239e3a6161a7dbd9","a50272c8e98d905d327b9ab5c9f705beb78b64285c8d2841f90f1192a8a49497"]))}
def read(roots):
    ts=[];vals=[]
    for i,asset in enumerate(["BTC","LTC"]):
        days=[];v=[]
        for m in MONTHS:
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[asset][m];a=json.loads(raw)["data"];assert a["pair"]==asset+"/USD"
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24;assert len(a["ohlc"])==n
            for j,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+j*3600
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([c,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals)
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
def run(roots):
    ts,d=read(roots);a=np.array([[float(1+i**2),float(i+1)] for i in range(40)]);f=features(a,35);q=a.copy();q[:,0]*=2;q[:,1]*=4;g=features(q,35);assert f[0]==g[0] and np.allclose(f[1],g[1]);q[36:]*=100;assert features(q,35)==g
    zz=np.arange(12,dtype=float).reshape(6,2);u=scale(zz,zz)[0];assert np.array_equal(u,scale(zz,zz*100)[0]);logistic(zz,zz,np.array([0,1,0,1,0,1]))
    rows=[];missing=0
    for t in range(31,len(ts)-1):
        if ts[t+1]-ts[t-31]!=32*3600:continue
        f=[features(d[i],t) for i in range(2)]
        if any(a is None for a in f):missing+=1;continue
        rows.append((ts[t+1],(d[:,t+1,0]>d[:,t,0]).astype(int),f))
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
    ix=np.array(samples,dtype=np.int32);out=[]
    for g,asset in enumerate(["BTC","LTC"]):
        tb=np.array([r[2][g][0] for r in tr]);trr=np.array([r[2][g][1] for r in tr]);eb=np.array([r[2][g][0] for r in te]);tee=np.array([r[2][g][1] for r in te]);y=np.array([r[1][g] for r in tr]);ev=np.array([r[1][g] for r in te]);year=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).month for r in te]);prior=float(y.mean());yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
        def fit_counts(x,z,k,fallback):
            n=np.bincount(x,minlength=k);w=np.bincount(x,weights=y,minlength=k);return np.where(n[z]>=20,((w+1)/(n+2))[z],fallback)
        last=fit_counts(tb[:,0],eb[:,0],2,prior);c=fit_counts(tb@np.array([8,4,2,1]),eb@np.array([8,4,2,1]),16,last)
        rs=np.column_stack([trr,tb[:,0]]);es=np.column_stack([tee,eb[:,0]]);probs=[last,c];steps=[]
        for a,b,q in [(tb,eb,False),(trr,tee,False),(rs,es,False),(rs,es,True)]:
            p,it=logistic(a,b,y,q);probs.append(p);steps.append(it)
        names=["LAST","COUNTS","BINLOG","REAL","REALSIGN","QUAD"];result=[]
        for j,p in enumerate(probs):
            m=met(ev,p,prior);v=p>prior;vs={}
            for bi in [0,1]:
                bp=probs[bi]>prior;d=(v==ev).astype(int)-(bp==ev).astype(int);delta=d[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
                vs[names[bi]]={"delta":m["ba"]-met(ev,probs[bi],prior)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((v!=bp).sum())}
            result.append({"name":names[j],"scores":m,"months":[met(ev[year==k],p[year==k],prior) for k in (11,12)],"vs":vs})
        out.append({"asset":asset,"iterations":steps,"results":result})
    return {"fixtures":"PASS","train_dates":len(tr),"dev_dates":len(te),"excluded_volume_or_median":missing,"hashes":H,"dev_segment_sizes":[len(s) for s in segments],"results":out}
if __name__=="__main__":
    assert len(sys.argv)==3
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

