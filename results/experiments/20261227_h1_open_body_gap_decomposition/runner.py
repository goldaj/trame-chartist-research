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
            rows[t]=(o,c)
    return rows
def features(rows,t):
    o,c=rows[t];pc=rows[t-3600][1]
    last=int(c>pc);body=int(c>o);gap=int(o>pc)-int(o<pc)+1
    a=math.log(o/pc);b=math.log(c/o)
    assert abs(a+b-math.log(c/pc))<1e-12
    return [last,body,gap,6*last+3*body+gap,2*last+int(abs(a)>abs(b))]
def dataset(rows,ts):
    f=[];y=[];dates=[]
    for t in ts:
        if not all(t+k*3600 in rows for k in range(-25,2)):continue
        # require entire history and target inside appropriate segment
        vals=features(rows,t);lag=features(rows,t-24*3600)[3]
        f.append(vals+[lag]);y.append(int(rows[t+3600][1]>rows[t][1]));dates.append(t+3600)
    return np.array(f),np.array(y),np.array(dates)
def fit(f,y,ef,j):
    prior=y.mean();n=np.bincount(f[:,j],minlength=12);k=np.bincount(f[:,j],weights=y,minlength=12);ln=np.bincount(f[:,0],minlength=2);lk=np.bincount(f[:,0],weights=y,minlength=2)
    a=ef[:,j];b=ef[:,0]
    p=np.where(n[a]>=20,(k[a]+1)/(n[a]+2),np.where(ln[b]>=20,(lk[b]+1)/(ln[b]+2),prior))
    return (p>prior).astype(int),int((n[a]<20).sum())
def ba(y,p):
    return float(np.mean([np.mean(p[y==k]==k) for k in (0,1)]))
def run(roots):
    rows=read(roots)
    fix={0:(100,100),3600:(101,99),7200:(99,105)}
    before=features(fix,3600);fix[7200]=(999,999);assert features(fix,3600)==before and before==[0,0,2,2,0]
    tr={t:r for t,r in rows.items() if t<1546300800};te={t:r for t,r in rows.items() if t>=1546300800}
    f,y,dates=dataset(tr,sorted(tr));ef,ey,ed=dataset(te,sorted(te))
    masks=[ed<1569888000,ed>=1572566400];assert sum(int(m.sum()) for m in masks)==len(ey)
    rng=np.random.default_rng(20261227)
    # Fixed independent circular block resampling within each contiguous DEV segment.
    blocks=[]
    for m in masks:
        ids=np.flatnonzero(m);nb=len(ids);starts=rng.integers(0,nb,size=(1000,math.ceil(nb/24)))
        a=ids[(starts[:,:,None]+np.arange(24))%nb].reshape(1000,-1)[:,:nb];blocks.append(a)
    ix=np.concatenate(blocks,axis=1);yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
    names=["LAST","BODY","GAP","JOINT","DOM","LAG"]
    p=[];repl=[]
    for j in range(6):
        q,r=fit(f,y,ef,j);p.append(q);repl.append(r)
    results=[]
    for j,name in enumerate(names):
        q=p[j];d=(q==ey).astype(int)-(p[0]==ey).astype(int);b=d[ix]
        ds=((b*(yb==0)).sum(axis=1)/n0+(b*(yb==1)).sum(axis=1)/n1)/2
        results.append({"name":name,"ba":ba(ey,q),"delta":ba(ey,q)-ba(ey,p[0]),"lower":float(np.sort(ds)[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((q!=p[0]).sum()),"fallback":repl[j],"block_ba":[ba(ey[m],q[m]) for m in masks]})
    agree=ef[:,0]==ef[:,1]
    diag={"agreement":float(agree.mean()),"gap_zero":float((ef[:,2]==1).mean()),"gap_dominant":float((ef[:,4]%2==1).mean()),"agree_n":int(agree.sum()),"disagree_n":int((~agree).sum()),"strata":[{"agree":bool(v),"n":int((agree==v).sum()),"last_ba":ba(ey[agree==v],p[0][agree==v]),"body_ba":ba(ey[agree==v],p[1][agree==v])} for v in [True,False] if len(set(ey[agree==v]))==2]}
    return {"fixtures":"PASS","train":len(y),"dev":len(ey),"hashes":HASHES,"diag":diag,"results":results}
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
