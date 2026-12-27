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
            rows[t]=c
    return rows




def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t] for t in ts]);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(8,len(ts)-1) if ts[t+1]-ts[t-8]==9*3600]);w=np.array([u[t-7:t+1] for t in valid]);word=w@2**np.arange(7,-1,-1);last=w[:,-1];state=np.abs(w.sum(axis=1)-4)
    y=u[valid+1];tt=ts[valid+1];stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    fit=np.flatnonzero(tt<stamp(2018,7));cal=np.flatnonzero((tt>=stamp(2018,7))&(tt<stamp(2019,1)));full=np.r_[fit,cal]
    a=np.arange(256);pc=np.array([i.bit_count() for i in range(256)]);xor=a[:,None]^a[None,:];h=pc[xor];K=.125**h*.875**(8-h);assert np.allclose(K.sum(axis=0),1,atol=1e-12,rtol=0)
    def predict(q,t):
        fc=np.array([np.bincount(word[q[y[q]==cls]],minlength=256)+4/256 for cls in range(2)]);fc/=fc.sum(axis=1,keepdims=True)
        ff=[np.stack([np.bincount(a&1,weights=f,minlength=2) for f in fc]),fc,fc@K]
        return np.array([(f[1]/f.sum(axis=0))[v[t]]>.5+1e-12 for f,v in zip(ff,[last,word,word])])
    ca=predict(fit,cal);cy=y[cal];rules=[];calinfo=[]
    for i,name in enumerate(["WORD","DIFFUSE"],1):
        diff=(ca[i]==cy).astype(int)-(ca[0]==cy).astype(int)
        gates=[set(),set(),set()]
        for k in range(5):
            mask=state[cal]==k;assert len(diff[mask])==mask.sum()
            n=int((mask&(ca[i]!=ca[0])).sum());g=[int(diff[mask&(cy==cls)].sum()) for cls in (0,1)]
            if n<12:continue
            if sum(g[j]/int((cy==j).sum()) for j in (0,1))>0:gates[0].add(k)
            if sum(g)>0:gates[1].add(k)
            if min(g)>=0 and max(g)>0:
                gates[2].add(k);assert k in gates[0] and k in gates[1]
        rules.extend(gates);calinfo.append(dict(alt=name,disagree=int((ca[i]!=ca[0]).sum()),gates=list(map(len,gates))))
    out=[]
    for menu,q in [("FIXED",fit),("REFIT",full)]:
        for i,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
            te=np.flatnonzero((tt>=lo)&(tt<hi));z=y[te];d=predict(q,te);n=len(te);assert np.all(np.diff(tt[te])==3600)
            rng=np.random.default_rng(20261228+i);ix=((rng.integers(0,n,(1000,math.ceil(n/24),1))+np.arange(24)[None,None,:])%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[z==0].mean()+v[z==1].mean())/2)
            def cmp(a,b):
                diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];dd=diff[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok]);raw=dd.mean(axis=1)
                low=lambda t:float(np.sort(t)[int(.05*len(t))])
                R=[int(((diff==1)&(z==k)).sum()) for k in (0,1)];H=[int(((diff==-1)&(z==k)).sum()) for k in (0,1)]
                return dict(delta=ba(diff),lower=low(bb),raw_delta=float(diff.mean()),raw_lower=low(raw),repairs=R,harms=H,flips=int((a!=b).sum()))
            names=["LAST","WORD","DIFFUSE"];dec=list(d);ginfo=[]
            for j,gates in enumerate(rules):
                alt=j//3+1;tag=["BA","RAW","PARETO"][j%3];nme=["WORD","DIFFUSE"][alt-1]+"-"+tag;mask=np.isin(state[te],list(gates));v=np.where(mask,d[alt],d[0]);names.append(nme);dec.append(v);ginfo.append(dict(name=nme,cells=len(gates),selected=int(mask.sum()),changes=int((v!=d[0]).sum())))
            out.append(dict(menu=menu,window=name,n=n,train=len(q),routes=ginfo,results=[dict(name=nm,ba=ba(v==z),accuracy=float((v==z).mean()),recall=[float((v[z==k]==k).mean()) for k in (0,1)],vsLAST=cmp(v,d[0])) for nm,v in zip(names,dec)]))
    return dict(hashes=HASHES,fit_n=len(fit),cal_n=len(cal),cal=calinfo,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
