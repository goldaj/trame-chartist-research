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

NAMES=["LAST","OTHER-FRESH","JOINT-FRESH","COMMON-FRESH","OTHER-LAG","JOINT-LAG"]
def state(d,t,g):
    r=np.log(d[:,t,0]/d[:,t-1,0]);old=np.log(d[1-g,t-1,0]/d[1-g,t-2,0]);a=int(r[g]>0);b=int(r[1-g]>0);c=int(old>0)
    return [a,b,a*2+b,int(r.sum()>0),c,a*2+c]
def ba(y,p):return float((np.mean(p[y==0]==0)+np.mean(p[y==1]==1))/2)
def sample(n,grain,seed):
    r=np.random.default_rng(seed);st=r.integers(0,n,size=(1000,int(np.ceil(n/grain))));return ((st[:,:,None]+np.arange(grain))%n).reshape(1000,-1)[:,:n]
def effect(s,y,ix):
    n1=s.sum();n0=len(s)-n1;d=float((y*s).sum()/n1-(y*(1-s)).sum()/n0);a=s[ix];b=y[ix];rr=(a*b).sum(axis=1)/a.sum(axis=1)-(b*(1-a)).sum(axis=1)/(1-a).sum(axis=1);v=np.sort(rr[np.isfinite(rr)])
    return {"effect":d,"lower":float(v[24]),"upper":float(v[975])}
def run(roots):
    ts,d=read(roots);assert len(ts)==4344
    f=state(d,50,0);q=d.copy();q[:,51:]*=2;assert state(q,50,0)==f
    q=d.copy();q[0,:,:3]*=2;q[1,:,:3]*=4;assert state(q,50,0)==f
    cut=int(dt.datetime(2018,4,1,tzinfo=dt.timezone.utc).timestamp());sets=[]
    for mask in [ts<cut,ts>=cut]:
        ds=d[:,mask];tt=ts[mask];assert all(np.diff(tt)==3600)
        x=np.array([[state(ds,t,g) for g in [0,1]] for t in range(2,len(tt)-1)],dtype=int);y=np.array([[int(ds[g,t+1,0]>ds[g,t,0]) for g in [0,1]] for t in range(2,len(tt)-1)],dtype=int);sets.append((x,y))
    tx,ty=sets[0];ex,ey=sets[1];assert len(tx)==2157 and len(ex)==2181
    ix=sample(len(ex),24,20261227);out=[];diags=[]
    for g,name in enumerate(["USD","EUR"]):
        x=tx[:,g];e=ex[:,g];y=ty[:,g];z=ey[:,g];prior=float(y.mean());ln=np.bincount(x[:,0],minlength=2);lk=np.bincount(x[:,0],weights=y,minlength=2);last=(lk+.5)/(ln+1)
        pred=[]
        for j in range(len(NAMES)):
            m=4 if j in [2,5] else 2;n=np.bincount(x[:,j],minlength=m);k=np.bincount(x[:,j],weights=y,minlength=m)
            a=e[:,j];p=(k[a]+.5)/(n[a]+1);f=n[a]<20;p[f]=last[e[f,0]] if j in [2,5] else prior
            pred.append(p>prior)
        base=pred[0];yy=z[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1)
        for j,p in enumerate(pred):
            delta=(p==z).astype(int)-(base==z).astype(int);b=delta[ix];ds=np.sort(((b*(yy==0)).sum(axis=1)/n0+(b*(yy==1)).sum(axis=1)/n1)/2);out.append({"asset":name,"name":NAMES[j],"ba":ba(z,p),"delta":ba(z,p)-ba(z,base),"lower":float(ds[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((base!=p).sum())})
        for period,f,lab in [("TRAIN",x,y),("TEST",e,z)]:
            for j in [0,1,4]:
                for grain in [24,168]:
                    diags.append({"asset":name,"period":period,"signal":NAMES[j],"grain":grain,**effect(f[:,j],lab,sample(len(lab),grain,20261227+grain))})
        agree=e[:,0]==e[:,1];counts=[]
        for state_,m in [("agree",agree),("disagree",~agree)]:
            n=np.bincount(z[m],minlength=2);k=np.bincount(z[m],weights=(base[m]==z[m]),minlength=2);global_n=np.bincount(z,minlength=2);rec=[float(k[i]/n[i]) if n[i] else None for i in [0,1]]
            counts.append({"group":state_,"n":int(m.sum()),"labels":n.tolist(),"correct":k.astype(int).tolist(),"recall":rec,"ba_mass":float(np.mean(k/global_n))})
        diags.append({"asset":name,"period":"TEST","decomposition":counts})
    return {"fixtures":"PASS","train":len(tx),"monitor":len(ex),"current_sign_disagreement":int((ex[:,0,0]!=ex[:,1,0]).sum()),"label_disagreement":int((ey[:,0]!=ey[:,1]).sum()),"results":out,"diagnostics":diags}
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
