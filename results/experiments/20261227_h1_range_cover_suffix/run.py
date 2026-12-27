"""H1 minimum suffix cover, four directories as in the paired H1 alphabet transport."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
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
            rows[t]=[c,lo,hi,v]
    return rows
def covers(intervals,lo,hi,hull=False):
    if hull:return min(a for a,b in intervals)<=lo and max(b for a,b in intervals)>=hi
    end=None
    for a,b in sorted((float(a),float(b)) for a,b in intervals):
        if end is None:
            if a<=lo<=b:end=b
        elif a<=end:end=max(end,b)
        else:return end>=hi
        if end is not None and end>=hi:return True
    return False
def duration(d,t,hull=False):
    for k in range(1,9):
        if covers(d[t-k:t,1:3],d[t,1],d[t,2],hull):return k
    return 9
def token(d,t,k):
    n=min(k,8)
    return [n/8.,float(k==9),math.log(d[t,0]/d[t-n,0])/math.sqrt(n)]
def feature(d,t):
    v=d[:,3];c=d[:,0]
    if min(v[t-32:t+1])<=0:return None
    base=np.array([math.log(c[t]/c[t-1]),math.log(c[t]/c[t-3]),math.log(c[t]/c[t-7]),np.mean(np.log(d[t-6:t+1,2]/d[t-6:t+1,1])),math.log(v[t]/np.median(v[t-30:t]))])
    u=duration(d,t);h=duration(d,t,True);lag=duration(d,t-1);assert h<=u
    return [base,np.r_[base,token(d,t,u)[:2]],np.r_[base,token(d,t,4)],np.r_[base,token(d,t,u)],np.r_[base,token(d,t,h)],np.r_[base,token(d,t,lag)]], [u,h,lag]
def met(y,pred,p):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y)),"logloss":float(np.mean(-y*np.log(p)-(1-y)*np.log1p(-p)))}
def run(roots):
    assert not covers([(1,2),(3,4)],1,4) and covers([(1,2),(3,4)],1,4,True)
    assert covers([(1,2),(2,4)],1,4) and not covers([(1,2),(2,4)],0,4)
    native=read(roots);ts=sorted(native);arr=np.array([native[t] for t in ts]);t=100;d=arr.copy();q=feature(d,t);d[t+1:]*=2;s=feature(d,t);assert q[1]==s[1] and all(np.array_equal(a,b) for a,b in zip(q[0],s[0]))
    segments=[];excluded=0
    for year in (2018,2019):
        dates=[t for t in ts if dt.datetime.fromtimestamp(t,tz=dt.timezone.utc).year==year]
        data=np.array([native[t] for t in dates]);rows=[]
        for t in range(32,len(dates)-1):
            if dates[t+1]-dates[t-32]!=33*3600:continue
            f=feature(data,t)
            if f is None:excluded+=1;continue
            rows.append((dates[t+1],int(data[t+1,0]>data[t,0]),f[0],f[1]))
        segments.append(rows)
    tr,te=segments;ey=np.array([r[1] for r in te]);ty=np.array([r[1] for r in tr]);n=np.bincount(ty,minlength=2);weight=.5/n[ty];assert len(te)>2700
    date_ids=np.array([r[0] for r in te]);block_masks=[date_ids<1569888000,date_ids>=1572566400];assert sum(int(m.sum()) for m in block_masks)==len(ey)
    state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        v=[]
        for m in block_masks:
            inds=np.flatnonzero(m);nb=len(inds);q=[]
            while len(q)<nb:
                a=int(rand()*nb);q.extend(inds[(a+np.arange(24))%nb].tolist())
            v.extend(q[:nb])
        samples.append(v)
    ix=np.array(samples,dtype=np.int32);yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);out=[]
    for j,name in enumerate(["BASE","DURATION","FIXE","UNION","HULL","LAG"]):
        x=np.array([r[2][j] for r in tr]);xe=np.array([r[2][j] for r in te]);mu=x.mean(axis=0);sd=x.std(axis=0);sd[sd==0]=1;x=(x-mu)/sd;xe=(xe-mu)/sd;w=np.zeros(x.shape[1]);b=0.
        assert np.isfinite(x).all() and np.isfinite(xe).all()
        for _ in range(700):
            p=1/(1+np.exp(-np.clip(x@w+b,-40,40)));e=(p-ty)*weight;b-=.15*e.sum();w-=.15*(x.T@e+.005*w)
        logit=xe@w+b;p=1/(1+np.exp(-np.clip(logit,-40,40)));pred=(logit>0).astype(int);m=met(ey,pred,p)
        out.append({"name":name,"scores":m,"blocks":[met(ey[m],pred[m],p[m]) for m in block_masks],"pred":pred})
    a=out[3]
    for b in out:
        diff=(a["pred"]==ey).astype(int)-(b["pred"]==ey).astype(int);delta=diff[ix];ds=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
        b["union_contrast"]={"union_minus_arm":a["scores"]["ba"]-b["scores"]["ba"],"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"lower":float(np.sort(ds)[49])}
    for b in out:del b["pred"]
    k=np.array([r[3] for r in te]); kt=np.array([r[3] for r in tr])
    return {"fixtures":"PASS","train":len(tr),"dev":len(te),"excluded_volume":excluded,"hashes":HASHES,"train_sha256":hashlib.sha256("\n".join(f"{r[0]}:{r[1]}" for r in tr).encode()).hexdigest(),"dev_sha256":hashlib.sha256("\n".join(f"{r[0]}:{r[1]}" for r in te).encode()).hexdigest(),"durations":{"union":np.bincount(k[:,0],minlength=10)[1:].tolist(),"hull":np.bincount(k[:,1],minlength=10)[1:].tolist(),"lag":np.bincount(k[:,2],minlength=10)[1:].tolist(),"different_hull":int((k[:,0]!=k[:,1]).sum()),"train_different_hull":int((kt[:,0]!=kt[:,1]).sum()),"train_union":np.bincount(kt[:,0],minlength=10)[1:].tolist()},"results":out}
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
