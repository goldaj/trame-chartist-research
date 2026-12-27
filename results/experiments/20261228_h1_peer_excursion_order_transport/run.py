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
def fields(w):
    a=b=0.;ia=ja=ib=jb=0
    for i in range(8):
        for j in range(i+1,9):
            v=w[j]-w[i]
            if v>a:a=v;ia=i;ja=j
            if -v>b:b=-v;ib=i;jb=j
    dom=int(np.sign(a-b)+1);order=int(np.sign(ja-jb)+1);rel=1 if not a or not b else 0 if ja<ib else 2 if jb<ia else 1
    return (a,b,ia,ja,ib,jb,dom,order,rel,int(np.sign(w[8]-w[0])+1))
def fixtures():
    for k in range(256):
        w=np.r_[0,np.cumsum([1 if (k>>i)&1 else -1 for i in range(8)])]
        a=fields(w);b=fields(-w);c=fields(3*w+2)
        assert a[0]==b[1] and a[1]==b[0] and a[2:4]==b[4:6] and a[4:6]==b[2:4] and a[6]+b[6]==2 and a[7]+b[7]==2 and a[8]==b[8]==1
        assert c[0]==3*a[0] and c[1]==3*a[1] and c[2:]==a[2:]
        low=high=w[0];up=dn=0
        for v in w[1:]:
            up=max(up,v-low);dn=max(dn,high-v);low=min(low,v);high=max(high,v)
        assert (up,dn)==a[:2]
    return 256
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])



def run(roots):
    ts,d=read(roots);c=d[:,:,0];v=d[:,:,1];l=np.zeros((3,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(9,len(ts)-1) if ts[t+1]-ts[t-9]==10*3600 and np.min(v[:,t-9:t+1])>0]);out=[]
    lc=np.log(c.astype(float));order=np.zeros_like(l);dom=np.zeros_like(l);rev=np.zeros_like(l);rel=0
    for g in range(3):
        for t in range(8,len(ts)):
            if ts[t]-ts[t-8]!=8*3600:continue
            w=lc[g,t-8:t+1];a=fields(w);b=fields(np.r_[w[0],w[1:8][::-1],w[8]])
            assert a[8]==b[8]==1
            rel+=1;order[g,t]=a[7]-1;dom[g,t]=a[6]-1;rev[g,t]=b[7]-1
    start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=valid[ts[valid+1]<start];te=valid[ts[valid+1]>=start]
    edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=3600)+1,len(te)];rng=np.random.default_rng(20261228)
    ix=np.concatenate([b+((rng.integers(0,e-b,size=(1000,math.ceil((e-b)/24)))[:,:,None]+np.arange(24))%(e-b)).reshape(1000,-1)[:,:e-b] for b,e in zip(edges[:-1],edges[1:])],axis=1)
    names=["LAST","COUNT","PEER-ORDER","PEER-DOM","COUNT-ORDER","OWN-ORDER","LAG-ORDER","REV-ORDER"];sizes=[2,6,10,10,30,18,30,30]
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[i for i in range(3) if i!=g];own=l[g];cnt=3*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
        o=order[peers].sum(axis=0)+2;d=dom[peers].sum(axis=0)+2;rr=rev[peers].sum(axis=0)+2;lag=np.roll(o,1)
        keys=[own,cnt,5*own+o,5*own+d,5*cnt+o,3*cnt+order[g]+1,5*cnt+lag,5*cnt+rr]
        probs=[fit(x[tr],yt,s)[x[te]] for x,s in zip(keys,sizes)];dec=[p>.5 for p in probs]
        def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),raw_delta=float(diff.mean()),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
        result=[dict(name=n,ba=ba(dec[j]==y),accuracy=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsLAG=cmp(dec[j],dec[6]),vsREV=cmp(dec[j],dec[7])) for j,n in enumerate(names)]
        out.append(dict(asset=asset,train=len(tr),test=len(te),classes=[int((y==k).sum()) for k in (0,1)],order_vs_lag=int((o[te]!=lag[te]).sum()),order_vs_rev=int((o[te]!=rr[te]).sum()),order_vs_dom=int((o[te]!=d[te]).sum()),results=result))
    return dict(fixtures=fixtures(),rel_constant=rel,hashes=H,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
