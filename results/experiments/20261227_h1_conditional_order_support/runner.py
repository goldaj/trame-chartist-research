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

NAMES=["LAST","BAG","BAGINV","BAGTURN","BAGJOINT","JOINTLAST"];SIZES=[2,9,27,27,81,162]
WORDS=((np.arange(256)[:,None]>>np.arange(7,-1,-1))&1)
def stat(w):
    return int(sum(w)),sum(int(w[i]==1 and w[j]==0) for i in range(8) for j in range(i+1,8)),int(np.sum(w[1:]!=w[:-1]))
ST=np.array([stat(w) for w in WORDS]);table=[]
for w,(k,inv,turn) in zip(WORDS,ST):
    assert inv==k*7-sum(i*w[i] for i in range(8))-k*(k-1)//2
    kr,ir,tr=stat(w[::-1]);assert kr==k and ir+inv==k*(8-k) and tr==turn
    s=ST[ST[:,0]==k];r=[min(2,int(3*(np.sum(s[:,j]<v)+.5*np.sum(s[:,j]==v))/len(s))) for j,v in [(1,inv),(2,turn)]]
    a,b=r;table.append([w[-1],k,k*3+a,k*3+b,k*9+a*3+b,k*18+a*6+b*2+w[-1]])
TABLE=np.array(table);LEGAL=[np.unique(TABLE[:,j]) for j in range(6)]
assert [len(x) for x in LEGAL]==[2,9,23,21,57,80]
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t] for t in ts]);data=[]
    for t in range(8,len(ts)-1):
        if ts[t+1]-ts[t-8]!=9*3600:continue
        w=(c[t-7:t+1]>c[t-8:t]).astype(int);key=int(w@2**np.arange(7,-1,-1));data.append((ts[t+1],TABLE[key],int(c[t+1]>c[t])))
    cut=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[x for x in data if x[0]<cut];te=[x for x in data if x[0]>=cut];X=np.array([x[1] for x in tr]);Y=np.array([x[2] for x in tr]);E=np.array([x[1] for x in te]);y=np.array([x[2] for x in te]);prob=[];pred=[];names=[]
    for j,k in enumerate(SIZES):
        cnt=np.array([np.bincount(X[Y==a,j],minlength=k) for a in [0,1]])
        for mode in ["NOMINAL","LEGAL","EQUAL-MASS"]:
            pseudo=np.full(k,.5) if mode=="NOMINAL" else np.zeros(k)
            if mode!="NOMINAL":pseudo[LEGAL[j]]=.5 if mode=="LEGAL" else .5*k/len(LEGAL[j])
            f=cnt+pseudo;f/=f.sum(axis=1,keepdims=True);assert np.allclose(f.sum(axis=1),1) and np.all(f[:,LEGAL[j]]>0)
            if mode!="NOMINAL":assert np.isclose(f[:,np.setdiff1d(np.arange(k),LEGAL[j])].sum(),0)
            s=f[1,E[:,j]]-f[0,E[:,j]];pred.append(s>0);prob.append(f[1,E[:,j]]/(f[0,E[:,j]]+f[1,E[:,j]]));names.append(NAMES[j]+"-"+mode)
    for j in [0,1]:
        assert np.array_equal(pred[j*3],pred[j*3+1]) and np.array_equal(pred[j*3],pred[j*3+2])
        assert np.allclose(prob[j*3],prob[j*3+1]) and np.allclose(prob[j*3],prob[j*3+2])
    rng=np.random.default_rng(20261227);ix=((rng.integers(0,len(te),size=(1000,math.ceil(len(te)/24)))[:,:,None]+np.arange(24))%len(te)).reshape(1000,-1)[:,:len(te)];yb=y[ix]
    def ba(ok):return float(np.mean([ok[y==a].mean() for a in [0,1]]))
    def cmp(p,b):
        d=(p==y).astype(int)-(b==y).astype(int);db=d[ix];s=((db*(yb==0)).sum(axis=1)/(yb==0).sum(axis=1)+(db*(yb==1)).sum(axis=1)/(yb==1).sum(axis=1))/2
        return dict(delta=ba(d),lower=float(np.sort(s)[50]),flips=int((p!=b).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum()))
    result=[]
    for j,n in enumerate(names):
        b=j//3*3;p=pred[j];result.append(dict(name=n,ba=ba(p==y),vsLAST=cmp(p,pred[0]),vsNOMINAL=cmp(p,pred[b]),prob_distinct=int((np.abs(prob[j]-prob[b])>1e-12).sum()),max_probability_difference=float(np.max(np.abs(prob[j]-prob[b])))))
    return dict(fixtures="PASS",hashes=HASHES,train=len(tr),test=len(te),legal=[len(x) for x in LEGAL],results=result)
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
