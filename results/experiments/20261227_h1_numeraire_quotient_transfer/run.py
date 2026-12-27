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
def feature(c,t,g):
    q=np.log(c[g]/c[1-g]);last=int(c[g,t]>c[g,t-1]);other=int(c[1-g,t-1]>c[1-g,t-2]);base=2*last+other
    def state(i):return int(q[i]-q[i-1]>1e-12),int(q[i]-np.median(q[i-24:i])>1e-12)
    a,b=state(t-1);x,y=state(t-25)
    return [last,base,2*base+a,2*base+b,4*base+2*a+b,4*base+2*x+y]
def met(y,pred):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y))}
def run(roots):
    ts,d=read(roots);c=d[:,:,0];x=np.array([[float(1+(j+i)**2) for j in range(60)] for i in range(2)]);f=feature(x,50,0);q=x.copy();q[1]*=2;assert feature(q,50,0)==f;q[1,50:]*=100;q[0,51:]*=100;assert feature(q,50,0)==f
    rows=[]
    for t in range(50,len(ts)-1):
        assert ts[t+1]-ts[t-50]==51*3600
        rows.append((ts[t+1],(c[:,t+1]>c[:,t]).astype(int),[feature(c,t,g) for g in range(2)]))
    cut=int(dt.datetime(2018,4,1,tzinfo=dt.timezone.utc).timestamp());tr=[r for r in rows if r[0]<cut];te=[r for r in rows if r[0]>=cut];state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        s=[]
        while len(s)<len(te):
            a=int(rand()*len(te));s.extend((a+np.arange(24))%len(te))
        samples.append(s[:len(te)])
    ix=np.array(samples,dtype=np.int32);out=[]
    for g,asset in enumerate(["USD","EUR"]):
        x=np.array([r[2][g] for r in tr]);xe=np.array([r[2][g] for r in te]);y=np.array([r[1][g] for r in tr]);ev=np.array([r[1][g] for r in te]);alt=np.array([r[1][1-g] for r in te]);month=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).month for r in te]);prior=float(y.mean());yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
        names=["LAST","OTHER","CHANGE","LEVEL","BOTH","LAG"];preds=[];probs=[];fb=[]
        for j,k in enumerate([2,4,8,8,16,16]):
            n=np.bincount(x[:,j],minlength=k);w=np.bincount(x[:,j],weights=y,minlength=k);q=(w+1)/(n+2);valid=n[xe[:,j]]>=20;prob=np.where(valid,q[xe[:,j]],prior if j==0 else probs[0 if j==1 else 1]);probs.append(prob);preds.append(prob>prior);fb.append(int((~valid).sum()))
        result=[]
        for j,p in enumerate(preds):
            m=met(ev,p);vs={}
            for bi in [0,1]:
                bp=preds[bi];d=(p==ev).astype(int)-(bp==ev).astype(int);delta=d[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
                vs[names[bi]]={"delta":m["ba"]-met(ev,bp)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((p!=bp).sum())}
            result.append({"name":names[j],"scores":m,"months":[met(ev[month==k],p[month==k]) for k in (4,5,6)],"fallback":fb[j],"vs":vs})
        out.append({"asset":asset,"results":result,"last_other_target_diagnostic":met(alt,preds[0]),"target_agreement":float(np.mean(ev==alt))})
    return {"fixtures":"PASS","train_dates":len(tr),"dev_dates":len(te),"hashes":HASHES,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==3
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

