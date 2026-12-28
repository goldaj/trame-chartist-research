"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
from fractions import Fraction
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
H["ETH"]={"2019-08":"abea507410fc259e2fbfdf2c792da56a288ecfbb27abd430458f37af6b98442d","2019-09":"f7fc2ce03792f4d4a1f565013f07eb3af05bbfabec669ebeeee9b119fe616d14","2019-11":"e69d3ed044f8995de15c22f639368c02715673b4d164487f0e21dce5a45d12a1","2019-12":"1556ea3774b4cf9c27a9e165e88af632a7888b9de514fcb0a591ded94cf89ccd"}
def read(roots):
    ts=[];vals=[]
    for i,asset in enumerate(["BTC","LTC","ETH"]):
        days=[];v=[]
        for m in MONTHS:
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[asset][m];a=json.loads(raw)["data"];assert a["pair"]==asset+"/USD"
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24;assert len(a["ohlc"])==n
            for j,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+j*3600
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object)
from itertools import product
def sign(x):return int(x>0)-int(x<0)
def surprise(hist,prev,cur):
    u=np.bincount([b for a,b in hist],minlength=8) if hist else np.zeros(8,dtype=int)
    q=np.bincount([b for a,b in hist if a==prev],minlength=8)
    N=len(hist);M=int(q.sum());U=int(u[cur])+1;Q=int(q[cur])+1
    change=sign(Q*(N+8)-U*(M+8))
    def independence(counts,n):
        prod=1
        for bit in range(3):prod*=1+sum(int(counts[j]) for j in range(8) if ((j^cur)&(1<<bit))==0)
        return prod,(n+2)**3
    I,J=independence(u,N);K,L=independence(q,M)
    return change,sign(U*J-I*(N+8)),sign(Q*L-K*(M+8))
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])
def run(roots):
    fixtures=0;z=list(product(range(8),repeat=2))
    for a,b in z:
        assert surprise(z,a,b)==(0,0,0) and surprise([],a,b)==(0,0,0)
        fixtures+=2
    ts,d=read(roots);c=d[:,:,0];s=np.zeros((3,len(ts)),dtype=int);s[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*3600])
    S=sum(s[i]*(1<<i) for i in range(3));A=np.zeros((len(ts),3),dtype=int);B=A.copy()
    for t in valid:
        for i in (t-1,t):
            h=[(int(S[j-1]),int(S[j])) for j in range(i-30,i)]
            h2=[(int(S[j-2]),int(S[j])) for j in range(i-30,i)]
            A[i]=surprise(h,int(S[i-1]),int(S[i]))
            B[i]=surprise(h2,int(S[i-2]),int(S[i]))

    start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=valid[ts[valid+1]<start];te=valid[ts[valid+1]>=start];assert ts[tr[-1]+1]<ts[te[0]+1] and np.all(np.diff(ts[te+1])==3600)
    rng=np.random.default_rng(20261228);nn=len(te);ix=((rng.integers(0,nn,(1000,math.ceil(nn/24),1))+np.arange(24))%nn).reshape(1000,-1)[:,:nn]
    out=[]
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[j for j in range(3) if j!=g];own=s[g];cnt=3*own+s[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
        ch,un,co=A.T;ch2,un2,co2=B.T
        assert np.array_equal(un[valid],un2[valid])
        keys=[own,cnt,S]+[3*cnt+v+1 for v in (ch,un,co,ch2,co2,np.roll(ch,1),np.roll(co,1))]+[9*cnt+3*(ch+1)+co+1]
        names=["LAST","COUNT","CURRENT-WORLD","COND-CHANGE","UNCOND-JOINT","COND-JOINT","LAG2-CHANGE","LAG2-JOINT","STALE-CHANGE","STALE-JOINT","JOINT"];sizes=[2,6,8]+[18]*7+[54]
        probs=np.array([fit(x[tr],yt,k)[x[te]] for x,k in zip(keys,sizes)]);dec=probs>.5
        def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
        result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsCURRENT=cmp(dec[j],dec[2]),vsUNCOND=cmp(dec[j],dec[4]),vsCOND=cmp(dec[j],dec[5]),vsLAG2=cmp(dec[j],dec[6]),vsSTALE=cmp(dec[j],dec[8])) for j,n in enumerate(names)]
        out.append(dict(asset=asset,classes=[int((y==a).sum()) for a in (0,1)],code_differences=[int((a[te]!=b[te]).sum()) for a,b in ((ch,ch2),(co,co2),(ch,np.roll(ch,1)),(un,co))],counts=[np.bincount(v[te]+1,minlength=3).tolist() for v in (ch,un,co)],results=result))
    return dict(fixtures=fixtures,hashes=H,train=len(tr),test=len(te),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
