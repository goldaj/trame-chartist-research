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
MONTHS=["2019-08","2019-09","2019-11","2019-12"]
H={"BTC":{m:HASHES[m] for m in MONTHS},"LTC":dict(zip(MONTHS,["baa0f06a3a36976f0e9a54809f30460cffdabb6df4974d21bedb522cdaf9023b","36dd5d174dc1b58ecfbb657b2d7e559b5498fa2da63a094b5447e8d4e6306dac","0059645573760d4b0abf8f996dadfa2e7d61cc87d1a81cef239e3a6161a7dbd9","a50272c8e98d905d327b9ab5c9f705beb78b64285c8d2841f90f1192a8a49497"]))}
H["ETH"]={"2019-08":"abea507410fc259e2fbfdf2c792da56a288ecfbb27abd430458f37af6b98442d","2019-09":"f7fc2ce03792f4d4a1f565013f07eb3af05bbfabec669ebeeee9b119fe616d14","2019-11":"e69d3ed044f8995de15c22f639368c02715673b4d164487f0e21dce5a45d12a1","2019-12":"1556ea3774b4cf9c27a9e165e88af632a7888b9de514fcb0a591ded94cf89ccd"}

def read_peer(root,asset):
    rows={}
    for m,h in H[asset].items():
        y,mo=map(int,m.split("-"));raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
        data=json.loads(raw)["data"];assert data["pair"]==asset+"/USD";start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(data["ohlc"])==n
        for i,z in enumerate(data["ohlc"]):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            rows[t]=(lo,hi,c,v)
    return rows
def data(rows):
    ts=np.array(sorted(rows)); w=np.array([rows[t] for t in ts]);low,high,c,vol=w.T
    r=np.r_[0,np.log(c[1:]/c[:-1])];amp=np.abs(r);rngv=np.log(high/low);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(33,len(ts)-1) if ts[t+1]-ts[t-33]==34*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    def key(t):
        return [*u[t-7:t],int(amp[t]>np.median(amp[t-32:t])),int(vol[t]>np.median(vol[t-32:t])),int(rngv[t]>np.median(rngv[t-32:t])),int(c[t]>(high[t]+low[t])/2)]
    return tt,np.array([key(t) for t in valid],dtype=int),y,last
def predict(train,test):
    x,y,last=train;z,ly=test
    f=np.stack([np.bincount(last[y==c],minlength=2)+.5 for c in (0,1)]);f/=f.sum(axis=1,keepdims=True)
    ps=[f[1,ly]/f[:,ly].sum(axis=0)];checks=0
    pars=[{i:None for i in range(7,11)},{i:None for i in range(11)},tree(x,y,last)]
    for p in pars:
        m=fit(x,y,last,p);checks+=normalization(m,p,11) if len(p)==11 else 0
        if len(p)<11:
            active=sorted(p);z0=np.zeros((2**len(p),11),dtype=int);z0[:,active]=np.array(list(product((0,1),repeat=len(p))))
            for c,l in product((0,1),repeat=2):assert abs(np.exp(ll(z0,c,l,m,p)).sum()-1)<1e-10;checks+=len(z0)
        log=np.zeros((2,len(z)))
        for c,l in product((0,1),repeat=2):
            ix=ly==l;log[c,ix]=np.log(f[c,l])+ll(z[ix],c,l,m,p)
        ps.append(1/(1+np.exp(log[0]-log[1])))
    return np.array(ps),checks

PRIOR=[{"asset":"BTC","window":"2019AugSep","ba":[0.5512223743782337,0.5492544681951489,0.5489400342057162,0.5500116565871472]},{"asset":"BTC","window":"2019NovDec","ba":[0.5686127588311709,0.5834637597232875,0.5782597467641213,0.5725412016965865]},{"asset":"LTC","window":"2019AugSep","ba":[0.5500861856685545,0.5443733070672248,0.5542230977591727,0.5465254863334155]},{"asset":"LTC","window":"2019NovDec","ba":[0.533139708072684,0.5475107003433517,0.560551008889516,0.5423349481836853]},{"asset":"ETH","window":"2019AugSep","ba":[0.5751003166243456,0.558830214113295,0.5578642747421549,0.5584128812815449]},{"asset":"ETH","window":"2019NovDec","ba":[0.5512042122481564,0.5639761603346632,0.5583566988403013,0.5265153664487625]}]
def run(roots):
    D=[data(read(roots[:4])),data(read_peer(roots[4],"LTC")),data(read_peer(roots[5],"ETH"))]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ts,x,y,l=D[0];tr=ts<stamp(2019,1);bt=(x[tr],y[tr],l[tr]);assert int(tr.sum())==8726
    def ba(a,z):
        return float(.5*(a[z==0].mean()+a[z==1].mean()))
    def draws(r,n,k=2000):
        return ((r.integers(0,n,size=(k,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(k,-1)[:,:n]
    def bb(d,y,ix):
        z=y[ix];v=d[ix];n0=(z==0).sum(axis=1);n1=(z==1).sum(axis=1);assert np.all(n0>0)&np.all(n1>0)
        return .5*((v*(z==0)).sum(axis=1)/n0+(v*(z==1)).sum(axis=1)/n1)
    def summary(a):
        return dict(lower=float(np.sort(a)[int(.05*len(a))]),upper=float(np.sort(a)[int(.95*len(a))]),sd=float(a.std()),mean=float(a.mean()))
    assets=["BTC","LTC","ETH"]
    r=np.random.default_rng(20261228);n=144
    z=np.tile([0,1],n//2);d=np.repeat([1,0,-1],48)
    ix=draws(r,n);single=bb(d,z,ix);sync=np.mean([single]*3,axis=0);assert np.allclose(single,sync)
    indep=np.mean([bb(d,z,draws(r,n)) for _ in range(3)],axis=0);assert not np.allclose(single,indep)
    fixture=dict(sync_sd=float(sync.std()),indep_sd=float(indep.std()),sync_equal=True)
    windows=[];checks=0;parity=0
    for j,(lo,hi,tag) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        labels=[];pred=[];base_ts=None
        for g,asset in enumerate(assets):
            ts,x,y,l=D[g];te=(ts>=lo)&(ts<hi);z=y[te];xt=x[te];lt=l[te];n=len(z);assert n==1430 and np.all(np.diff(ts[te])==3600)
            if base_ts is None:base_ts=ts[te]
            else:assert np.array_equal(base_ts,ts[te])
            P,ck=predict(bt,(xt,lt));checks+=ck; p=P>.5; ref=next(q for q in PRIOR if q["asset"]==asset and q["window"]==tag)
            for i,a in enumerate(p):assert abs(ba(a==z,z)-ref["ba"][i])<1e-12;parity+=1
            labels.append(z);pred.append(p)
        rng=np.random.default_rng(20261228+j);sidx=draws(rng,n);iidx=[draws(rng,n) for g in range(3)]
        arms=[]
        for i,name in enumerate(["NB-CANDLE","NB-ALL"],1):
            diff=[(p[i]==z).astype(int)-(p[0]==z).astype(int) for p,z in zip(pred,labels)];pairs=[]
            for g,h in combinations(range(3),2):
                a,b=diff[g],diff[h]; pairs.append(dict(pair=assets[g]+"/"+assets[h],corr=float(np.corrcoef(a,b)[0,1]),both_repair=int(((a==1)&(b==1)).sum()),expected_repair=float((a==1).sum()*(b==1).sum()/n),both_harm=int(((a==-1)&(b==-1)).sum()),expected_harm=float((a==-1).sum()*(b==-1).sum()/n)))
            synch=np.mean([bb(d,z,sidx) for d,z in zip(diff,labels)],axis=0)
            ind=np.mean([bb(d,z,ix) for d,z,ix in zip(diff,labels,iidx)],axis=0)
            arms.append(dict(name=name,delta_mean=float(np.mean([ba(d,z) for d,z in zip(diff,labels)])),asset_deltas=[ba(d,z) for d,z in zip(diff,labels)],synchronous=summary(synch),independent=summary(ind),pairs=pairs))
        windows.append(dict(window=tag,n=n,arms=arms))
    return dict(hashes=HASHES,peer_hashes={k:H[k] for k in ("LTC","ETH")},parity=parity,normalization_checks=checks,fixture=fixture,windows=windows)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
