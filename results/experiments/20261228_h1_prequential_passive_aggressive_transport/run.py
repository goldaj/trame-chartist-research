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
            rows[t]=(lo,hi,c,v)
    return rows




def run(roots):
    from copy import deepcopy
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];v=w[:,3];rg=np.log(w[:,1]/w[:,0]);r=np.r_[0,np.diff(np.log(c))];sg=np.r_[0,(np.diff(c)>0).astype(int)]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    idx=np.array([i for i in range(33,len(ts)-1) if ts[i+1]-ts[i-33]==34*3600]);tt=ts[idx+1];y=sg[idx+1];last=sg[idx];small=np.array([np.ones(len(idx)),2*last-1]).T/np.sqrt(2)
    rich=np.array([[1,2*sg[i]-1,*[2*sg[j]-1 for j in range(i-7,i)],2*int(abs(r[i])>np.median(abs(r[i-32:i])))-1,2*int(v[i]>np.median(v[i-32:i]))-1,2*int(rg[i]>np.median(rg[i-32:i]))-1,2*int(c[i]>(w[i,0]+w[i,1])/2)-1] for i in idx])/np.sqrt(13)
    assert rich.shape[1]==13
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    n=np.bincount(y[tr],minlength=2);caps=.05*len(tr)/(2*n)
    lf=[]
    for j in (0,1):
        m=np.bincount(y[tr][last[tr]==j],minlength=2);lf.append(int(m[1]*n[0]>m[0]*n[1]))
    def init(d):return [np.zeros(d),np.zeros(d),0,0]
    def step(st,x,y,cap):
        sign=2*int(y)-1;t=min(cap,max(0.,1-sign*np.dot(st[0],x))/np.dot(x,x));st[0]+=t*sign*x;st[2]+=1;st[3]+=int(t>0);st[1]+=(st[0]-st[1])/st[2];return t
    fixtures=0
    for yy in (0,1):
        for cap in (.01,.05,.5,2):
            for x in map(np.array,([1.,0.],[0.,2.],[1.,1.],[-1.,1.])):
                st=init(2);t=step(st,x,yy,cap);assert abs(t-min(cap,1/np.dot(x,x)))<1e-12;assert abs(np.dot(st[0],x)*(2*yy-1)-t*np.dot(x,x))<1e-12;fixtures+=1
    s=init(2);a=init(13)
    for i in tr:step(s,small[i],y[i],caps[y[i]]);step(a,rich[i],y[i],caps[y[i]])
    names=["LAST","PA-LAST-FROZEN","PA-LAST-ONLINE","PA-RICH-FROZEN","PA-RICH-ONLINE","AVG-RICH-FROZEN","AVG-RICH-ONLINE","PA-RICH-DELAY"]
    out=[]
    dec=lambda st,x,avg=False:int(np.dot(st[1 if avg else 0],x)>0)
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        ix0=np.flatnonzero((tt>=lo)&(tt<hi));assert np.all(np.diff(tt[ix0])==3600)
        z=y[ix0];k=len(z);so=deepcopy(s);ao=deepcopy(a);dl=deepcopy(a);preds=[];pending=None
        for i in ix0:
            x,b=small[i],rich[i];preds.append([lf[last[i]],dec(s,x),dec(so,x),dec(a,b),dec(ao,b),dec(a,b,True),dec(ao,b,True),dec(dl,b)])
            step(so,x,y[i],caps[y[i]]);step(ao,b,y[i],caps[y[i]])
            if pending is not None:step(dl,pending[0],pending[1],caps[pending[1]])
            pending=(b,y[i])
        ds=np.array(preds).T;rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==cl)).sum()) for cl in (0,1)],harms=[int(((diff==-1)&(z==cl)).sum()) for cl in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=np.bincount(z,minlength=2).tolist(),updates=[so[3]-s[3],ao[3]-a[3],dl[3]-a[3]],results=[dict(name=nm,ba=ba(ds[i]==z),raw=float((ds[i]==z).mean()),vsLAST=cmp(ds[i],ds[0]),vsFrozenRich=cmp(ds[i],ds[3]),vsFrozenAvg=cmp(ds[i],ds[5]),vsFrozenLast=cmp(ds[i],ds[1])) for i,nm in enumerate(names)]))
    return dict(train=len(tr),hashes=HASHES,fixtures=fixtures,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
