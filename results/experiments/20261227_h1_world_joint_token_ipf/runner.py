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
B=((np.arange(8)[:,None]>>np.arange(2,-1,-1))&1)
def enc(x):return x@np.array([4,2,1])
def norm(x):return x/x.sum()
def product(p):return np.prod(np.where(B,p,1-p),axis=1)
def ipf(q,target):
    q=q.copy()
    for i in range(1000):
        for j in range(3):
            mask=B[:,j]==1;m=q[mask].sum();q[mask]*=target[j]/m;q[~mask]*=(1-target[j])/(1-m)
        if np.max(np.abs(q@B-target))<1e-10:
            assert np.isclose(q.sum(),1,atol=1e-12)
            return q,i+1
    raise AssertionError("IPF convergence")
def run(roots):
    ts,d=read(roots);c=d[:,:,0];v=d[:,:,1];s=np.zeros((3,len(ts)),dtype=int);s[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    q=norm(np.arange(8)+1.);same,it=ipf(q,q@B);assert np.allclose(q,same,atol=1e-13)
    target=np.array([.25,.4,.7]);f,it=ipf(q,target);assert np.max(np.abs(f@B-target))<1e-10
    for i in [0,1]:
        a=4*i;u=f[a:a+4];z=q[a:a+4];assert np.isclose(u[0]*u[3]/(u[1]*u[2]),z[0]*z[3]/(z[1]*z[2]),rtol=1e-12)
    z,it=ipf(product(np.array([.1,.2,.3])),target);assert np.allclose(z,product(target),atol=1e-10)
    valid=[t for t in range(2,len(ts)-1) if ts[t+1]-ts[t-2]==3*3600 and np.min(v[:,t-2:t+1])>0]
    cut=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=np.array([t for t in valid if ts[t+1]<cut]);te=np.array([t for t in valid if ts[t+1]>=cut])
    assert len(tr)==1452 and len(te)==1448
    X=s[:,tr].T;Y=s[:,tr+1].T;E=s[:,te].T;YT=s[:,te+1].T;xs=enc(X);ys=enc(Y);es=enc(E);yt=enc(YT);prior=Y.mean(axis=0)
    root=np.bincount(ys,minlength=8);pair=np.array([np.bincount(ys[xs==j],minlength=8) for j in range(8)]);rootp=norm(root+.5)
    def own(z):return np.array([(Y[X[:,j]==z[j],j].sum()+.5)/((X[:,j]==z[j]).sum()+1) for j in range(3)])
    ownm=np.array([own(z) for z in B]);worldm=(pair@B+.5)/(pair.sum(axis=1,keepdims=True)+1)
    names=["ROOT","OWN","JOINT-WORLD","IPF-OWN","IPF-WORLD","ONLINE-ROOT","ONLINE-IPF-OWN"];out=[];online=root.copy();its=[];errs=[]
    for i,k in enumerate(es):
        a,ia=ipf(rootp,ownm[k]);b,ib=ipf(rootp,worldm[k]);onlinep=norm(online+.5);f,ic=ipf(onlinep,ownm[k]);its.extend([ia,ib,ic]);errs.extend([np.max(abs(a@B-ownm[k])),np.max(abs(b@B-worldm[k])),np.max(abs(f@B-ownm[k]))])
        out.append([rootp,product(ownm[k]),norm(pair[k]+.5),a,b,onlinep,f])
        online[yt[i]]+=1
    pred=np.array(out).transpose(1,0,2);assert np.allclose(pred.sum(axis=2),1,atol=1e-12)
    prob=pred@B;dec=prob>prior[None,None,:]
    for j in [3,6]:
        close=np.abs(prob[j]-prior)<=1e-9;dec[j][close]=dec[1][close];assert np.array_equal(dec[j],dec[1]),"projection decision"
    idx=np.arange(len(te));nll=-np.log(pred[:,idx,yt]);ml=-np.log(np.where(YT[None,:,:],prob,1-prob)).sum(axis=2);dep=nll-ml;top=pred.argmax(axis=2)==yt;brier=((pred-np.eye(8)[yt][None,:,:])**2).sum(axis=2);assert np.max(abs(dep[1]))<1e-12
    month=np.array([dt.datetime.fromtimestamp(int(ts[t+1]),tz=dt.timezone.utc).month for t in te]);groups=[np.where(month==m)[0] for m in (11,12)];rng=np.random.default_rng(20261227);ix=np.concatenate([g[((rng.integers(0,len(g),size=(1000,math.ceil(len(g)/24)))[:,:,None]+np.arange(24))%len(g)).reshape(1000,-1)[:,:len(g)]] for g in groups],axis=1)
    def ba(ok,y):return float(np.mean([ok[y==a].mean() for a in [0,1]]))
    results=[]
    for j,n in enumerate(names):
        gains={}
        for b in [0,1,3]:
            delta=nll[b]-nll[j];gains[names[b]]=dict(mean=float(delta.mean()),lower=float(np.sort(delta[ix].mean(axis=1))[50]))
        results.append(dict(name=n,top=float(top[j].mean()),nll=float(nll[j].mean()),marginal_nll=float(ml[j].mean()),dependency=float(dep[j].mean()),brier=float(brier[j].mean()),gains=gains,assets=[dict(asset=a,ba=ba(dec[j,:,g]==YT[:,g],YT[:,g]),flips=int((dec[j,:,g]!=dec[1,:,g]).sum())) for g,a in enumerate(["BTC","LTC","ETH"])],month=[dict(month=k,nll=float(nll[j,month==k].mean()),top=float(top[j,month==k].mean())) for k in (11,12)]))
    return dict(fixtures="PASS",hashes=H,train=len(tr),test=len(te),max_iterations=max(its),max_marginal_error=max(errs),results=results)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
