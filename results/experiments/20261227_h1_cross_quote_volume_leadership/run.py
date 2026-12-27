"""H1 relative quote-volume pilot: USD and EUR directory arguments."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
HASHES=[
  {
    "2018-01": "007da2f49530adc43801bb53ea8965a80b2ec1e8cd6bd140a719bc86e8233d31",
    "2018-02": "ebbca787208c4243d878d4e07c41ac4556ea3e5f58fa42bfc12672482a2e27be",
    "2018-03": "74b794d2f2221925d3f62094b67de75989acd02a9094a027d7e69e253e35de0d",
    "2018-04": "4922175b5b1702a71f4a15753ffe638d163f737c5878f7a9d2fe8923112d28d4",
    "2018-05": "f8cd754629a336a713d871d752b9cd574d7871d8991c61d2ae4d73a7c205b5b9",
    "2018-06": "cbbfcf080e1476ee9d88694774363b3b4ef428dec42e31102ca64ea3c5b4c31a"
  },
  {
    "2018-01": "4d0b4bfadc2d8252d05f3c14ad5f0fbee318574ed24b6c14b941c2c8a87a2f23",
    "2018-02": "ffb0dbda20d5d072a2bded4b2fde31c0ed160d5ec004b0a4481f3d4f532f3f1c",
    "2018-03": "2b09e1e86490c77a4e381ce1cbbef83627c1e44f8c98ba14a7857380bb2d82f0",
    "2018-04": "41741a8a8f8e61d928fe6106ba3846282d55b94cb80b945cd61d2c131bd6d2d7",
    "2018-05": "d5ecd41a8d2f7b2fd0525b7f7b3f630df96d20f5aa2329feabce9266af7c5d33",
    "2018-06": "e4131d6d62c90fbbb197b00d3c4b12d1a02d63ed49957b9f417c66530907003f"
  }
]
def read(roots):
    ts=[];vals=[]
    for i,coin in enumerate(["BTC/USD","BTC/EUR"]):
        days=[];v=[]
        for m,h in HASHES[i].items():
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
            a=json.loads(raw)["data"];assert a["pair"]==coin
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
            assert len(a["ohlc"])==n
            for k,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+k*3600
                o,hi,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=hi and vol>=0 and all(map(math.isfinite,(o,hi,l,c,vol)))
                days.append(t);v.append([c,l,hi,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals)
def basic(d,t):
    c=d[:,0];v=d[:,3]
    return np.array([math.log(c[t]/c[t-1]),math.log(c[t]/c[t-3]),math.log(c[t]/c[t-6]),np.mean(np.log(d[t-5:t+1,2]/d[t-5:t+1,1])),math.log(v[t]/np.median(v[t-30:t]))])
def feature(d,t):
    if np.min(d[0,t-31:t+1,3])<=0 or np.min(d[1,t-32:t,3])<=0:return None
    a=basic(d[0],t);b=basic(d[1],t-1);base=np.r_[a,b];dif=a[-1]-b[-1];lag=basic(d[0],t-1)[-1]-basic(d[1],t-2)[-1]
    sg=np.sign([a[0],b[0]]);vol=a[-1]
    return [a,base,np.r_[base,dif],np.r_[base,dif,dif*sg],np.r_[base,lag,lag*sg],np.r_[base,vol,vol*sg]]
def met(y,pred,p):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y)),"logloss":float(np.mean(-y*np.log(p)-(1-y)*np.log1p(-p)))}
def run(roots):
    ts,d=read(roots);t=400;f=feature(d,t);q=d.copy();q[0,:,3]*=2;q[1,:,3]*=3;g=feature(q,t);assert all(np.allclose(a,b,rtol=0,atol=1e-12) for a,b in zip(f,g))
    q=d.copy();q[1,t:]*=2;q[0,t+1:]*=3;g=feature(q,t);assert all(np.array_equal(a,b) for a,b in zip(f,g))
    cut=int(dt.datetime(2018,4,1,tzinfo=dt.timezone.utc).timestamp());sets=[];excluded=0
    for m in (ts<cut,ts>=cut):
        dates=ts[m];data=d[:,m,:];rows=[]
        for t in range(32,len(dates)-1):
            if dates[t+1]-dates[t-32]!=33*3600:continue
            f=feature(data,t)
            if f is None:excluded+=1;continue
            rows.append((dates[t+1],int(data[0,t+1,0]>data[0,t,0]),f))
        sets.append(rows)
    tr,te=sets;ey=np.array([r[1] for r in te]);ty=np.array([r[1] for r in tr]);n=np.bincount(ty,minlength=2);weight=.5/n[ty];assert len(te)>2000
    state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        v=[]
        while len(v)<len(ey):
            a=int(rand()*len(ey));v.extend((a+np.arange(24))%len(ey))
        samples.append(v[:len(ey)])
    ix=np.array(samples,dtype=np.int32);yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);out=[]
    for j,name in enumerate(["BASE","EUR","REL","SIGN","LAG","USDVOL"]):
        x=np.array([r[2][j] for r in tr]);xe=np.array([r[2][j] for r in te]);mu=x.mean(axis=0);sd=x.std(axis=0);sd[sd==0]=1;x=(x-mu)/sd;xe=(xe-mu)/sd;w=np.zeros(x.shape[1]);b=0.
        assert np.isfinite(x).all() and np.isfinite(xe).all()
        for _ in range(700):
            p=1/(1+np.exp(-np.clip(x@w+b,-40,40)));e=(p-ty)*weight;b-=.15*e.sum();w-=.15*(x.T@e+.005*w)
        logit=xe@w+b;p=1/(1+np.exp(-np.clip(logit,-40,40)));pred=(logit>0).astype(int);m=met(ey,pred,p)
        month=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).month for r in te]);out.append({"name":name,"scores":m,"months":[met(ey[month==y],pred[month==y],p[month==y]) for y in (4,5,6)],"pred":pred})
    def contrast(a,b):
        diff=(a["pred"]==ey).astype(int)-(b["pred"]==ey).astype(int);delta=diff[ix];ds=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
        return {"versus":b["name"],"delta":a["scores"]["ba"]-b["scores"]["ba"],"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"lower":float(np.sort(ds)[49])}
    for a in out:
        a["contrasts"]=[contrast(a,b) for b in out[:2]]+([contrast(a,b) for b in (out[2],out[4],out[5])] if a["name"]=="SIGN" else [])
    for a in out:del a["pred"]
    return {"fixtures":"PASS","train":len(tr),"dev":len(te),"excluded_volume":excluded,"hashes":HASHES,"train_sha256":hashlib.sha256("\n".join(f"{r[0]}:{r[1]}" for r in tr).encode()).hexdigest(),"dev_sha256":hashlib.sha256("\n".join(f"{r[0]}:{r[1]}" for r in te).encode()).hexdigest(),"results":out}
if __name__=="__main__":
    assert len(sys.argv)==3
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
