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
from collections import deque
class Model:
    def __init__(self,w=None):
        self.w=w;self.n=np.zeros(8,int);self.k=np.zeros(8,int);self.q=deque()
    def add(self,s,y):
        self.n[s]+=1;self.k[s]+=y
        if self.w is not None:
            self.q.append((s,y))
            if len(self.q)>self.w:
                a,b=self.q.popleft();self.n[a]-=1;self.k[a]-=b
    def p(self,s):return (self.k[s]+1)/(self.n[s]+2)
def weights(l):
    a=np.exp(-(l-l.min()));return a/a.sum()
def met(y,p,prior):
    decision=p>prior;n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(decision==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(decision==y)),"brier":float(np.mean((p-y)**2))}
def run(roots):
    from copy import deepcopy
    rows=read(roots);test=Model(2)
    for s,y in [(0,1),(1,0),(2,1)]:test.add(s,y)
    assert test.n.tolist()==[0,1,1,0,0,0,0,0] and test.k.sum()==1 and abs(weights(np.array([2.,1.,0.,4.])).sum()-1)<1e-12
    a=test.p(2);test.add(2,0);assert a!=test.p(2)
    sets=[]
    for ts in [[t for t in sorted(rows) if t<1546300800],[t for t in sorted(rows) if t>=1546300800]]:
        c=[rows[t] for t in ts];ix=[t for t in range(3,len(ts)-1) if ts[t+1]-ts[t-3]==4*3600]
        sets.append((np.array([sum(int(c[t-j]>c[t-j-1])*(1<<j) for j in range(3)) for t in ix]),np.array([int(c[t+1]>c[t]) for t in ix]),np.array([ts[t+1] for t in ix])))
    tr,y,td=sets[0];te,ev,ed=sets[1];prior=float(y.mean());blocks=[ed<1569888000,ed>=1572566400];assert sum(b.sum() for b in blocks)==len(ev)
    experts=[Model(w) for w in [None,72,336,1440]]
    for s,k in zip(tr,y):
        for ex in experts:ex.add(s,k)
    fixed=deepcopy(experts[0]);probs=[];l=np.zeros(4);lag=np.zeros(4);q=deque();dominant=np.zeros(4,int);lagdom=np.zeros(4,int)
    for s,k in zip(te,ev):
        a=np.array([ex.p(s) for ex in experts]);w=weights(l);wl=weights(lag);dominant[np.argmax(w)]+=1;lagdom[np.argmax(wl)]+=1
        probs.append([fixed.p(s),*a,float(a.mean()),float(a@w),float(a@wl)])
        loss=(a-k)**2;l=.99*l+loss;q.append(loss)
        if len(q)>24:lag=.99*lag+q.popleft()
        for ex in experts:ex.add(s,k)
        for ex in experts[1:]:assert ex.n.sum()==len(ex.q)==ex.w and ex.k.sum()==sum(v for _,v in ex.q)
    p=np.asarray(probs).T;state=20261227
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
    names=["FIT","FULL","W72","W336","W1440","MIX","ROUTER","LAG"];result=[]
    for j,pp in enumerate(p):
        m=met(ev,pp,prior);contrasts={};v=pp>prior
        for bi in [0,1]:
            bp=p[bi]>prior;d=(v==ev).astype(int)-(bp==ev).astype(int);delta=d[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            contrasts[names[bi]]={"delta":m["ba"]-met(ev,p[bi],prior)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((v!=bp).sum())}
        result.append({"name":names[j],"scores":m,"blocks":[met(ev[b],pp[b],prior) for b in blocks],"vs":contrasts})
    return {"fixtures":"PASS","train":len(y),"dev":len(ev),"hashes":HASHES,"label_digest":hashlib.sha256("\n".join(f"{t}:{v}" for t,v in zip(ed,ev)).encode()).hexdigest(),"dominant_expert":{"ROUTER":dominant.tolist(),"LAG":lagdom.tolist()},"results":result}
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

