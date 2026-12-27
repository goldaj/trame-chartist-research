"""Shared asset-relative grammar. Six input directories as in the world-leadership pilot."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
HASHES=[
["bbbdafc4ed9c907508658897f0a8952d5a0ded98b2d6b5acd8b79ba49db981fe","ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef","edaff15361d551c68b0d8b2cea1c60aff6605579378dab01f6456ded3a3c1cee","ff873b907b8c4d0866bbef1d04482c42eb9f1b55ee03a40b7bb642bca59bbafd"],
["2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"],
["949b87768ec6823974f9eb16620488af3ecf25da7cf162ddf44db45ce0acb8b8","2dfe2c5fe5d91fce673348b5aba060e7c98749866103ab199003ca9c969cc6a2","a755baeda64476820f8197e69e46f7990bdda4008a48adbc825ac448305dbe56","ddb9fbfea386da265e129537ff7a6f9449321ac9e0a30dae44d2bde49569ffab"],
["e303e15323f565abdec36a3fed076f48fdb878e30498360d81b31a06f5d3f011","00f6e86a6daec6e3677dc9d2a682f9dbbf644615b71e16551bf431c4d6510c38","ce5bcd7e1f80b2dbc7567999f099527734331ea5995601e66899a89e43f28166","92c38c83d7b7cab7a5ef95d1efaa606298165d5192efdfc642e52782b570a951"]]
def read(roots):
    ts=[];vals=[];trim=[]
    for i,coin in enumerate(["BTC","ETH","XRP","LTC"]):
        days=[];v=[]
        for j,y in enumerate(range(2018,2022)):
            d=roots[2*i+(j>=2)] if i<2 else roots[i+2]
            raw=(Path(d)/f"{y}.json").read_bytes()
            assert hashlib.sha256(raw).hexdigest()==HASHES[i][j],(coin,y)
            a=json.loads(raw)["data"];assert a["pair"]==coin+"/USD"
            start=int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp());n=365+calendar.isleap(y);end=start+n*86400
            z=a["ohlc"];keep=[r for r in z if start<=int(r["timestamp"])<end];trim.append({"asset":coin,"year":y,"outside":len(z)-len(keep)})
            assert len(keep)==n
            for k,row in enumerate(keep):
                t=int(row["timestamp"]);assert t==start+k*86400
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([c,h,l,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals),trim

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
def extra(d,t,g):
    vals=[]
    for i in range(4):
        if i==g:continue
        c=d[i,:,0];v=d[i,:,1];r=math.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]));m=float(np.median(h));mv=float(np.median(v[t-30:t]))
        if m<=0 or np.min(v[t-30:t+1])<=0:return None
        vals.append([r/m,math.log(v[t]/mv)])
    v=np.array(vals);return np.r_[np.median(v[:,0]),np.ptp(v[:,0]),np.median(v[:,1])],v.ravel()
def pack(d,t,g):
    f=features(d[g],t);a=extra(d,t-1,g);b=extra(d,t-8,g)
    if f is None or a is None or b is None:return None
    local=np.r_[f[1],f[0][0]];return f[0][0],[local,np.r_[local,a[0]],np.r_[local,a[1]],np.r_[local,b[0]],np.r_[local,b[1]]]
def run(roots):
    ts,d,trim=read(roots);d=d[:,:,[0,3]];a=np.array([[[float(1+(i+j)**2),float(i+j+1)] for i in range(45)] for j in range(4)]);f=pack(a,39,0);b=a.copy();b[:,:,0]*=np.array([2,4,8,16])[:,None];b[:,:,1]*=2;assert all(np.allclose(x,y) for x,y in zip(f[1],pack(b,39,0)[1]));b[1:,39:]*=100;b[0,40:]*=100;assert all(np.allclose(x,y) for x,y in zip(f[1],pack(b,39,0)[1]))
    zz=np.arange(12,dtype=float).reshape(6,2);u=scale(zz,zz)[0];assert np.array_equal(u,scale(zz,zz*100)[0]);logistic(zz,zz,np.array([0,1,0,1,0,1]))
    rows=[];missing=0
    for t in range(39,len(ts)-1):
        f=[pack(d,t,g) for g in range(4)]
        if any(a is None for a in f):missing+=1;continue
        rows.append((ts[t+1],(d[:,t+1,0]>d[:,t,0]).astype(int),f))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[r for r in rows if r[0]<cut];te=[r for r in rows if r[0]>=cut];state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        s=[]
        while len(s)<len(te):
            a=int(rand()*len(te));s.extend((a+np.arange(30))%len(te))
        samples.append(s[:len(te)])
    ix=np.array(samples,dtype=np.int32);out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        tb=np.array([r[2][g][0] for r in tr]);eb=np.array([r[2][g][0] for r in te]);y=np.array([r[1][g] for r in tr]);ev=np.array([r[1][g] for r in te]);year=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).year for r in te]);prior=float(y.mean());yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
        n=np.bincount(tb,minlength=2);w=np.bincount(tb,weights=y,minlength=2);last=np.where(n[eb]>=20,((w+1)/(n+2))[eb],prior);probs=[last];steps=[]
        for j in range(5):
            a=np.array([r[2][g][1][j] for r in tr]);b=np.array([r[2][g][1][j] for r in te]);p,it=logistic(a,b,y);probs.append(p);steps.append(it)
        names=["LAST","LOCAL","MARKET","DETAIL","MARKET-LAG","DETAIL-LAG"];result=[]
        for j,p in enumerate(probs):
            m=met(ev,p,prior);v=p>prior;vs={}
            for bi in [0,1]:
                bp=probs[bi]>prior;d0=(v==ev).astype(int)-(bp==ev).astype(int);delta=d0[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
                vs[names[bi]]={"delta":m["ba"]-met(ev,probs[bi],prior)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d0==1).sum()),"harms":int((d0==-1).sum()),"flips":int((v!=bp).sum())}
            result.append({"name":names[j],"scores":m,"years":[met(ev[year==k],p[year==k],prior) for k in (2020,2021)],"vs":vs})
        out.append({"asset":asset,"iterations":steps,"results":result})
    return {"fixtures":"PASS","train_dates":len(tr),"monitor_dates":len(te),"excluded_volume_or_median":missing,"trim":trim,"hashes":HASHES,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

