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
def cat(x):return int(x>.0001)+int(x>.001)+int(x>.005)
def features(c,t):
    r=np.abs(np.log(np.asarray(c[t-23:t+1])/np.asarray(c[t-24:t])));last=int(c[t]>c[t-1]);size=cat(r[-1]);vol=cat(np.median(r));lag=cat(r[-2]);return [last,last*4+size,last*4+vol,(last*4+size)*4+vol,last*2+int(r[-1]>np.median(r)),last*4+lag],size
def met(y,pred):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2);ba=float(np.mean(k/n)) if np.all(n>0) else None
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":ba,"acc":float(np.mean(pred==y)) if len(y) else None}
def run(roots):
    rows=read(roots);c=np.array([100+i*.2 for i in range(30)]);f=features(c,24);assert features(c*2,24)==f;c[25]=100000;assert features(c,24)==f
    sets=[]
    for ts in [[t for t in sorted(rows) if t<1546300800],[t for t in sorted(rows) if t>=1546300800]]:
        c=[rows[t] for t in ts];ix=[t for t in range(24,len(ts)-1) if ts[t+1]-ts[t-24]==25*3600]
        sets.append((np.array([features(c,t)[0] for t in ix]),np.array([int(c[t+1]>c[t]) for t in ix]),np.array([ts[t+1] for t in ix]),np.array([0 if c[t+1]==c[t] else 1+cat(abs(math.log(c[t+1]/c[t]))) for t in ix]),np.array([features(c,t)[1] for t in ix])))
    tr,y,td,_,_=sets[0];te,ev,ed,amp,cur=sets[1];prior=float(y.mean());blocks=[ed<1569888000,ed>=1572566400];assert sum(b.sum() for b in blocks)==len(ev)
    state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        s=[]
        for b in blocks:
            inds=np.flatnonzero(b);v=[];n=len(inds)
            while len(v)<n:
                a=int(rand()*n);v.extend(inds[(a+np.arange(24))%n].tolist())
            s.extend(v[:n])
        samples.append(s)
    ix=np.array(samples,dtype=np.int32);yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
    names=["LAST","SIZE","VOL","BOTH","REL","LAG"];preds=[];fb=[]
    for j,k in enumerate([2,8,8,32,4,8]):
        n=np.bincount(tr[:,j],minlength=k);w=np.bincount(tr[:,j],weights=y,minlength=k);q=(w+1)/(n+2);valid=n[te[:,j]]>=20;prob=np.where(valid,q[te[:,j]],prior if j==0 else p0)
        if j==0:p0=prob
        preds.append(prob>prior);fb.append(int((~valid).sum()))
    result=[]
    for j,p in enumerate(preds):
        m=met(ev,p);bp=preds[0];d=(p==ev).astype(int)-(bp==ev).astype(int);delta=d[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
        result.append({"name":names[j],"scores":m,"blocks":[met(ev[b],p[b]) for b in blocks],"fallback":fb[j],"vs_LAST":{"delta":m["ba"]-met(ev,bp)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((p!=bp).sum())}})
    def diag(a,classes):
        out=[];n=np.bincount(ev,minlength=2)
        for k in range(classes):
            mask=a==k;m=met(ev[mask],preds[0][mask]);lab=np.array(m["labels"]);cor=np.array(m["correct"])
            contrib=float(np.sum(cor/n)/2);excess=float(np.sum((cor-.5*lab)/n)/2);out.append({"class":k,"scores":m,"contribution":contrib,"excess_over_50":excess})
        assert abs(sum(z["contribution"] for z in out)-result[0]["scores"]["ba"])<1e-12
        return out
    return {"fixtures":"PASS","train":len(y),"dev":len(ev),"hashes":HASHES,"label_digest":hashlib.sha256("\n".join(f"{t}:{v}" for t,v in zip(ed,ev)).encode()).hexdigest(),"future_amplitude_diagnostic":diag(amp,5),"current_amplitude_diagnostic":diag(cur,4),"results":result}
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

