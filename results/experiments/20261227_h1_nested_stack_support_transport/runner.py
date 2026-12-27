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
            rows[t]=(lo,hi,c)
    return rows

NAMES=["LAST","ADJACENT","DEPTH","NESTED","ROLL","LAG"]
def contains(a,b):return a[0]<=b[0] and a[1]>=b[1]
def parse(r):
    stack=[];out=[]
    for t,v in enumerate(r):
        while stack and not contains(r[stack[-1]],v):stack.pop()
        stack.append(t);m=stack[0];root=r[m]
        assert all(contains(r[x],r[y]) for x,y in zip(stack,stack[1:]))
        out.append((len(stack),t-m,int(t>0 and contains(r[t-1],v)),int(2*math.log(v[2])>math.log(root[0])+math.log(root[1])),m))
    return out
def block(r):
    st=parse(r);out=[]
    for t in range(15,len(r)-1):
        dep,age,adj,pos,_=st[t];last=int(r[t][2]>r[t-1][2]);a=r[t-7:t+1]
        roll=int(2*math.log(r[t][2])>math.log(min(v[0] for v in a))+math.log(max(v[1] for v in a)))
        dl,al,_,pl,_=st[t-7]
        cat=lambda d,a,p: (min(d,3)-1)*6+(0 if a==0 else 1 if a<=3 else 2)*2+p
        out.append([t,int(r[t+1][2]>r[t][2]),last,last*2+adj,last*3+min(dep,3)-1,last*18+cat(dep,age,pos),last*18+cat(dep,age,roll),last*18+cat(dl,al,pl),dep,age,int(pos!=roll)])
    return np.array(out,dtype=int)
def fit(x,y,e):
    prior=float(y.mean());n=np.bincount(x[:,0],minlength=2);k=np.bincount(x[:,0],weights=y,minlength=2);last=(k+.5)/(n+1)
    out=[];fb=[]
    for j in range(len(NAMES)):
        m=[2,4,6,36,36,36][j];nn=np.bincount(x[:,j],minlength=m);kk=np.bincount(x[:,j],weights=y,minlength=m);idx=e[:,j]
        v=(kk[idx]+.5)/(nn[idx]+1);f=nn[idx]<20;v[f]=last[e[f,0]]
        out.append(v>prior);fb.append(int(f.sum()))
    return np.array(out),fb,(last>prior).astype(int).tolist()
def ba(y,p):return float((np.mean(p[y==0]==0)+np.mean(p[y==1]==1))/2)
def run(roots):
    rows=read(roots);ts=sorted(rows);blocks=[]
    for t in ts:
        if not blocks or t!=blocks[-1][-1]+3600:blocks.append([])
        blocks[-1].append(t)
    assert [len(x) for x in blocks]==[8760,1464,1464]
    fx=[(1,10,5),(2,8,5),(3,7,5),(1,9,7),(11,12,11),(11,12,12)];f=parse(fx);assert [v[0] for v in f]==[1,2,3,2,1,2] and [v[4] for v in f]==[0,0,0,0,4,4]
    assert parse(fx[:4]+[(20,30,25)])[:4]==f[:4] and parse(fx[4:])[0][-1]==0
    data=[block([rows[t] for t in b]) for b in blocks]
    tr=data[0];te=np.concatenate(data[1:]);z=te[:,1];n=len(te);assert n==2896
    seed=20261227
    def rng():
        nonlocal seed
        seed^=(seed<<13)&0xffffffff;seed^=seed>>17;seed^=(seed<<5)&0xffffffff;seed&=0xffffffff
        return seed/4294967296
    samples=[]
    for _ in range(1000):
        v=[];offset=0
        for d in data[1:]:
            w=[]
            while len(w)<len(d):
                start=int(rng()*len(d));w.extend((start+np.arange(24))%len(d))
            v.extend(np.array(w[:len(d)])+offset);offset+=len(d)
        samples.append(v)
    ix=np.array(samples,dtype=np.int32);yy=z[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1)
    def compare(p,b):
        d=(p==z).astype(int)-(b==z).astype(int);dd=d[ix];s=np.sort(((dd*(yy==0)).sum(axis=1)/n0+(dd*(yy==1)).sum(axis=1)/n1)/2)
        return {"delta":ba(z,p)-ba(z,b),"lower":float(s[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((p!=b).sum())}
    result=[];first=None
    for start in [15,22,39]:
        a=tr[tr[:,0]>=start];p,fb,orientation=fit(a[:,2:8],a[:,1],te[:,2:8])
        if first is None:first=p.copy()
        result.append({"start":start,"train":len(a),"test":len(te),"last_orientation":orientation,
        "results":[{"name":name,"ba":ba(z,p[j]),"fallback":fb[j],"changed_vs_initial_support":int((p[j]!=first[j]).sum()),**compare(p[j],p[0]),"nested_vs":compare(p[3],p[j])} for j,name in enumerate(NAMES)]})
    return {"fixtures":"PASS","block_lengths":[len(b) for b in blocks],"depths":[int((te[:,8]==1).sum()),int((te[:,8]==2).sum()),int((te[:,8]>=3).sum())],"location_different":int(te[:,10].sum()),"results":result}
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
