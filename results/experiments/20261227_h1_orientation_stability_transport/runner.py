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

def fit(x):
    y=x[:,2];p=float(y.mean());n=np.bincount(x[:,1],minlength=2);k=np.bincount(x[:,1],weights=y,minlength=2)
    return ((k+.5)/(n+1)>p).astype(int),p
def diff(x):
    return float(x[x[:,1]==1,2].mean()-x[x[:,1]==0,2].mean())
def samples(lengths,size,seed):
    rng=np.random.default_rng(seed);out=[]
    for n in lengths:
        a=rng.integers(0,n,size=(1000,int(np.ceil(n/size))))
        out.append(((a[:,:,None]+np.arange(size))%n).reshape(1000,-1)[:,:n])
    return np.concatenate([v+sum(lengths[:i]) for i,v in enumerate(out)],axis=1)
def ba(y,p):return float((np.mean(p[y==0]==0)+np.mean(p[y==1]==1))/2)
def run(roots):
    rows=read(roots);ts=sorted(rows);blocks=[]
    for t in ts:
        if not blocks or t!=blocks[-1][-1]+3600:blocks.append([])
        blocks[-1].append(t)
    assert [len(x) for x in blocks]==[8760,1464,1464]
    data=[]
    for b in blocks:
        data.append(np.array([[b[t+1]+3600,int(rows[b[t]]>rows[b[t-1]]),int(rows[b[t+1]]>rows[b[t]])] for t in range(15,len(b)-1)],dtype=np.int64))
    tr=data[0];te=np.concatenate(data[1:]);assert len(tr)==8744 and len(te)==2896 and tr[-1,0]<te[0,0]
    fixture=np.array([[0,0,0],[1,0,1],[2,1,0],[3,1,1]])
    assert diff(fixture)==0
    f=np.array([[i,i%2,i%2] for i in range(10)]);assert diff(f)==1 and fit(f)[0].tolist()==[0,1]
    last,prior=fit(tr);constant=int(prior>.5);pref=[fit(tr[n:])[0] for n in [0,7,14,30,90,180,365]]
    agree=sum(np.array_equal(v,last) for v in pref)
    # Right-closed target intervals: last close exactly at next quarter boundary belongs to prior quarter.
    q=np.array([(dt.datetime.fromtimestamp(int(t)-1,tz=dt.timezone.utc).month-1)//3 for t in tr[:,0]])
    era=np.array([fit(tr[q==i])[0] for i in range(4)]);votes=era.sum(axis=0);er=np.where(votes==2,constant,(votes>2).astype(int))
    gates=[];intervals=[]
    for grain in [24,168]:
        ix=samples([len(tr)],grain,20261227+grain);v=tr[ix];s=v[:,:,1];y=v[:,:,2];d=(s*y).sum(axis=1)/s.sum(axis=1)-(y*(1-s)).sum(axis=1)/(1-s).sum(axis=1);d=np.sort(d);lo=float(d[24]);hi=float(d[975]);intervals.append({"grain":grain,"lower":lo,"upper":hi});gates.append([0,1] if lo>0 else [1,0] if hi<0 else [constant,constant])
    names=["LAST","PERSIST","REVERSE","CONSTANT","PREFIX","ERA","BLOCK-GATE24","BLOCK-GATE168"]
    orient=np.array([last,[0,1],[1,0],[constant,constant],last if agree==7 else [constant,constant],er,*gates],dtype=int)
    z=te[:,2];pred=orient[:,te[:,1]];base=pred[0];ix=samples([len(d) for d in data[1:]],24,20261227);yy=z[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1)
    result=[]
    for j,name in enumerate(names):
        p=pred[j];delta=(p==z).astype(int)-(base==z).astype(int);d=delta[ix];ds=np.sort(((d*(yy==0)).sum(axis=1)/n0+(d*(yy==1)).sum(axis=1)/n1)/2);cut=len(data[1])
        result.append({"name":name,"orientation":orient[j].tolist(),"ba":ba(z,p),"ba_aug_sep":ba(z[:cut],p[:cut]),"ba_nov_dec":ba(z[cut:],p[cut:]),"delta":ba(z,p)-ba(z,base),"lower":float(ds[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((p!=base).sum())})
    return {"fixtures":"PASS","train":len(tr),"monitor":len(te),"prefixAgree":agree,"prefixOrientations":[v.tolist() for v in pref],"eraOrientations":era.tolist(),"effect":diff(tr),"intervals":intervals,"results":result}
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
