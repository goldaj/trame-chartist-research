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
def feature(c,t,d):
    k=2*int(c[t-2]>c[t-3])+int(c[t-1]>c[t-2]);n=(8 if k in (0,3) else 1) if d=="switch" else int(d)
    return k, math.log(c[t]/c[t-n])/math.sqrt(n)
def valid(ts,t):return t>=8 and t+1<len(ts) and ts[t+1]-ts[t-8]==9*3600
def q(sorted_,p):return sorted_[int(p*(len(sorted_)-1))]
def cells(c,x,pairs,y):
    idx=c*3+(x>pairs[c,0]).astype(int)+(x>pairs[c,1]).astype(int)
    return np.bincount(idx,minlength=12),np.bincount(idx,weights=y,minlength=12)
def nll(n,y):
    p=(y+1)/(n+2);return float(np.sum(-y*np.log(p)-(n-y)*np.log1p(-p)))
def fit(c,x,y,grid,base,mode):
    fixed=np.tile(base,(4,1));pairs=[np.array([a,b]) for i,a in enumerate(grid) for b in grid[i+1:] if a<b]
    if mode=="FIXE":return fixed,0
    if mode=="GLOBAL":
        best=math.inf;chosen=None
        for p in pairs:
            pp=np.tile(p,(4,1));n,k=cells(c,x,pp,y)
            if np.min(n)>=20:
                s=nll(n,k)
                if s<best:best=s;chosen=pp
        return (fixed,4) if chosen is None else (chosen,0)
    out=fixed.copy();reverts=0
    for i in range(4):
        best=math.inf;chosen=None
        for p in pairs:
            pp=np.tile(p,(4,1));n,k=cells(c,x,pp,y);n=n[3*i:3*i+3];k=k[3*i:3*i+3]
            if np.min(n)>=20:
                s=nll(n,k)
                if s<best:best=s;chosen=p
        if chosen is None:reverts+=1
        else:out[i]=chosen
    return out,reverts
def met(y,pred,p):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y)),"logloss":float(np.mean(-y*np.log(p)-(1-y)*np.log1p(-p)))}
def run(roots):
    rows=read(roots)
    x=list(range(1,12));f=feature(x,8,1);z=x.copy();z[9]=200;assert feature(z,8,1)==f and feature(x,8,8)!=f
    ts0=list(range(0,36000,3600));assert valid(ts0,8);ts0[-1]+=3600;assert not valid(ts0,8)
    assert fit(np.array([0]),np.array([0.]),np.array([1]),[-1,0,1],[-1,1],"CONTEXT")[1]==4
    segments=[[t for t in sorted(rows) if t<1546300800],[t for t in sorted(rows) if t>=1546300800]]
    sets=[]
    for ts in segments:
        c=[rows[t] for t in ts];ix=[t for t in range(8,len(ts)-1) if valid(ts,t)]
        y=np.array([int(c[t+1]>c[t]) for t in ix]);dates=np.array([ts[t+1] for t in ix]);sets.append((ts,c,ix,y,dates))
    tr,te=sets;ty,ey=tr[3],te[3];prior=float(np.mean(ty));assert np.bincount(ey,minlength=2).min()>0
    date_ids=te[4];block_masks=[date_ids<1569888000,date_ids>=1572566400];assert sum(int(m.sum()) for m in block_masks)==len(ey)
    # Bootstrap each contiguous block separately: preserve gaps and use 24 h circular resamples within block.
    state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        out=[]
        for m in block_masks:
            inds=np.flatnonzero(m);nb=len(inds);v=[]
            while len(v)<nb:
                a=int(rand()*nb);v.extend(inds[(a+np.arange(24))%nb].tolist())
            out.extend(v[:nb])
        samples.append(out)
    ix=np.array(samples,dtype=np.int32);yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
    results=[]
    for d in [1,3,8,"switch"]:
        ta,ea=[np.array([feature(s[1],t,d) for t in s[2]]) for s in sets];tc,tx=ta[:,0].astype(int),ta[:,1];ec,ex=ea[:,0].astype(int),ea[:,1]
        sorted_=np.sort(tx);base=[q(sorted_,1/3),q(sorted_,2/3)];grid=[q(sorted_,k/8) for k in range(1,8)]
        for mode in ["FIXE","GLOBAL","CONTEXT","DECALÉ"]:
            labels=np.roll(ty,-137) if mode=="DECALÉ" else ty
            pairs,reverts=fit(tc,tx,labels,grid,base,mode);n,k=cells(tc,tx,pairs,ty);s=ec*3+(ex>pairs[ec,0]).astype(int)+(ex>pairs[ec,1]).astype(int)
            p=np.where(n[s]>0,(k[s]+1)/(n[s]+2),prior);pred=(p>prior).astype(int)
            if mode=="FIXE":bp=pred.copy();bm=met(ey,pred,p)
            diff=(pred==ey).astype(int)-(bp==ey).astype(int);delta=diff[ix];ds=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            m=met(ey,pred,p);results.append({"duration":d,"mode":mode,"scores":m,"blocks":[met(ey[b],pred[b],p[b]) for b in block_masks],"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"delta":m["ba"]-bm["ba"],"lower":float(np.sort(ds)[49]),"reverts":reverts})
    return {"fixtures":"PASS","train":len(ty),"dev":len(ey),"train_sha256":hashlib.sha256("\n".join(f"{t}:{y}" for t,y in zip(tr[4],ty)).encode()).hexdigest(),"dev_sha256":hashlib.sha256("\n".join(f"{t}:{y}" for t,y in zip(te[4],ey)).encode()).hexdigest(),"hashes":HASHES,"results":results}
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
