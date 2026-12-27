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
import csv, io, zipfile
MONTHS=['2019-08','2019-09','2019-11','2019-12']
MH=["367c5ece72129de80347c34bbd24e6f5f868711ce66b0a830c6945c4259e7d33","6bed8bcf250caedf243cd890cdffd93b6266e7f3007a8bb7e6d13b95a15645f1","6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7","bb30eef0f17336dccac395b3ff60df077160548485a3230c6fe62387f48fc79a"]
def phase(a):
    a=np.asarray(a[:59]);q=a[:,2].sum();n=a[:,3].sum()
    if q<=0 or n<=0:return None
    s=q/n;assert abs(q-n*s)<=max(1e-8,q*1e-12)
    return q,n,s
def relative(m,t):
    q=np.array([m[t-i*3600] for i in range(1,25)]);v=np.array(m[t]);return (v>np.median(q,axis=0)).astype(int)
def read(roots):
    cd={};minu={};counts=[]
    for i,m in enumerate(MONTHS):
        y,mo=map(int,m.split("-"));start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        raw=(Path(roots[0])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==HASHES[m];d=json.loads(raw)["data"];assert d["pair"]=="BTC/USD" and len(d["ohlc"])==n
        for j,r in enumerate(d["ohlc"]):
            t=int(r["timestamp"]);assert t==start+j*3600;cd[t]=float(r["close"]);assert math.isfinite(cd[t]) and cd[t]>0
        path=Path(roots[1+(i>=2)])/f"BTCUSDT-1m-{m}.zip";raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==MH[i]
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            csvname=z.namelist();assert len(csvname)==1
            q={};k=0;lastts=-1
            with z.open(csvname[0]) as f:
                for r in csv.reader(io.TextIOWrapper(f)):
                    assert len(r)==12
                    ts=int(r[0]);assert start*1000<=ts<(start+n*3600)*1000 and ts%60000==0 and ts>lastts and int(r[6])==ts+59999;lastts=ts
                    o,c,v,h,l=map(float,(r[1],r[4],r[7],r[2],r[3]));b=int(r[8])
                    assert all(map(math.isfinite,(o,c,v,b,h,l))) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0 and b>=0
                    t=(ts//3600000)*3600;minute=(ts//60000)%60;q.setdefault(t,{})[minute]=[o,c,v,b,h,l];k+=1
            for j in range(n):
                t=start+j*3600;u=q.get(t,{})
                minu[t]=phase([u[k] for k in range(59)]+[[1,1,1,0,1,1]]) if all(k in u for k in range(59)) else None
            counts.append(k)
    return cd,minu,counts
def met(y,p):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(y==p),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(y==p))}
def run(roots):
    a=[[10,10,100,2,11,9] for _ in range(59)]+[[100,200,15000,100,200,100]]
    f=phase(a);assert f==(5900,118,50)
    b=np.array(a);b[-1]=[100,200,300,300,200,100];assert phase(b)==f
    q={i*3600:(float(i+1)**2,float(i+1),float(i+1)) for i in range(25)};z={t:(v[0]*2,v[1],v[2]*2) for t,v in q.items()};assert np.array_equal(relative(q,24*3600),relative(z,24*3600))
    cd,mn,counts=read(roots);rows=[];excluded=0
    for t in sorted(cd):
        if t-3600 not in cd or t+3600 not in cd:continue
        if any(mn.get(t-i*3600) is None for i in range(26)):excluded+=1;continue
        last=int(cd[t]>cd[t-3600]);vol,n,s=relative(mn,t);_,ln,ls=relative(mn,t-3600)
        rows.append((t,int(cd[t+3600]>cd[t]),[last,last*2+vol,last*2+n,last*2+s,last*4+n*2+s,last*4+ln*2+ls]))
    cut=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp())
    train=[r for r in rows if r[0]<cut];dev=[r for r in rows if r[0]>=cut];tr=np.array([r[2] for r in train]);te=np.array([r[2] for r in dev]);y=np.array([r[1] for r in train]);ev=np.array([r[1] for r in dev]);prior=y.mean()
    state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    segments=np.split(np.arange(len(dev)),[i for i in range(1,len(dev)) if dev[i][0]-dev[i-1][0]!=3600])
    s=[]
    for _ in range(1000):
        v=[]
        for seg in segments:
            w=[];n=len(seg)
            while len(w)<n:
                a=int(rand()*n);w.extend(seg[(a+np.arange(24))%n].tolist())
            v.extend(w[:n])
        s.append(v)
    ix=np.array(s,dtype=np.int32);yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
    out=[];pred=[];probs=[];fb=[];cells=[]
    for j,k in enumerate([2,4,4,4,8,8]):
        n=np.bincount(tr[:,j],minlength=k);w=np.bincount(tr[:,j],weights=y,minlength=k);q=(w+1)/(n+2);valid=n[te[:,j]]>=20;fi=np.where(valid,q[te[:,j]],prior if j==0 else probs[0]);probs.append(fi);pred.append(fi>prior);fb.append(int((~valid).sum()));cells.append(int((n>=20).sum()))
    months=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).month for r in dev])
    for j,name in enumerate(["LAST","VOLUME","COUNT","SIZE","JOINT","LAG"]):
        p=pred[j];m=met(ev,p);vs={}
        for bi in [0,1]:
            bp=pred[bi];d=(p==ev).astype(int)-(bp==ev).astype(int);delta=d[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            vs[["LAST","VOLUME"][bi]]={"delta":m["ba"]-met(ev,bp)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((p!=bp).sum())}
        out.append({"name":name,"scores":m,"months":[met(ev[months==k],p[months==k]) for k in [11,12]],"vs":vs,"fallback":fb[j],"cells_supported":cells[j]})
    return {"fixtures":"PASS","train":len(y),"dev":len(ev),"excluded_gap_or_volume":excluded,"dev_segment_sizes":[len(s) for s in segments],"minute_counts":counts,"m1_hashes":dict(zip(MONTHS,MH)),"h1_hashes":{m:HASHES[m] for m in MONTHS},"label_sha256":hashlib.sha256("\n".join(f"{r[0]}:{r[1]}" for r in dev).encode()).hexdigest(),"results":out}
if __name__=="__main__":
    assert len(sys.argv)==4
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

