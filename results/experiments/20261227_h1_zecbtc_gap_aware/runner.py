import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math, zipfile, csv, io
from pathlib import Path
BTC_HASHES={"2019-08":"221616f07d96e6a377e2e45422ede816bef930b075652a043e9f7523b99fb121","2019-09":"5d8dd5bac7ca82534f7de3f4303922843397bb3f8db2d7882eaed4d381f6cd2d","2019-11":"5fe3f9dbb257dd5e33e3a9a0f1f8c162dea3fd08bb4dad882d5bfb78e53997fd","2019-12":"ff3a4e886c00c7b72d98a1ff74a7656996a416a27ceb50e6e33fc882a3e84d79"}
ZEC_EXPECTED={"ZECBTC-1h-2019-08.zip":"407aad50f44a74f5a615531fc96c180048dcadf03614cf039b8048e07ebb1a51","ZECBTC-1h-2019-09.zip":"81def571f13ed0815cb96c51a8e6164c29b59a64f93ce748ca4b64354886aab5","ZECBTC-1h-2019-11.zip":"aa840113fea7cbf4bbd9eca015eb8350ba754998a3b3006b500a6ffd3fc63cad","ZECBTC-1h-2019-12.zip":"900087804403bfa091eab70225f783a93ed7ee47b049a2507d51bc7d5fb26346"}
MISSING={"2019-08":8,"2019-09":0,"2019-11":4,"2019-12":0}
def read(roots):
    ts=[];btc=[];zt=[];zec=[];hashes={}
    for month,h in BTC_HASHES.items():
        y,m=map(int,month.split("-"));start=int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,m)[1]*24
        raw=(Path(roots[0])/(month+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
        a=json.loads(raw)["data"];assert a["pair"]=="BTC/USD" and len(a["ohlc"])==n
        for i,r in enumerate(a["ohlc"]):
            t=int(r["timestamp"]);assert t==start+i*3600
            o,hi,lo,c,v=[float(r[k]) for k in ("open","high","low","close","volume")];assert 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and all(map(math.isfinite,(o,hi,lo,c,v)))
            ts.append(t);btc.append(c)
        name=f"ZECBTC-1h-{month}.zip";raw=(Path(roots[1])/name).read_bytes();parts=(Path(roots[1])/(name+".CHECKSUM")).read_text().split();assert len(parts)==2 and parts[1]==name
        h=hashlib.sha256(raw).hexdigest();assert h==parts[0] and h==ZEC_EXPECTED[name];hashes[name]=h
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert z.namelist()==[name[:-4]+".csv"];a=list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())))
        assert len(a)==n-MISSING[month]
        for i,r in enumerate(a):
            assert len(r)==12
            t=int(r[0]);assert start*1000<=t<(start+n*3600)*1000 and t%3600000==0 and int(r[6])==t+3600000-1
            o,hi,lo,c,v=map(float,r[1:6]);assert 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and all(map(math.isfinite,(o,hi,lo,c,v)));zt.append(t//1000);zec.append(c)
    assert len(ts)==2928 and len(set(ts))==2928 and len(zt)==2916 and len(set(zt))==2916 and zt==sorted(zt) and set(zt)<=set(ts); common=dict(zip(ts,btc));return np.array(zt),np.array([[common[t] for t in zt],zec]),hashes
def state(c,t):
    r=np.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]))
    return 2*int(r>0)+int(abs(r)>=np.median(h))
def features(d,t,i):
    a=state(d[i],t);b=state(d[1-i],t-1);lag=state(d[1-i],t-8)
    return [a//2,a,2*(a//2)+b//2,a*4+b,a*4+lag,b//2]
def ba(y,p):return float(np.mean([np.mean(p[y==k]==k) for k in (0,1)]))
def run(roots):
    ts,d,h=read(roots)
    fix=d[:,:100].copy();f=features(fix,50,0);fix[1,50:]*=7;fix[0,51:]*=2;assert features(fix,50,0)==f
    t=np.array([i for i in range(40,len(ts)-1) if ts[i+1]-ts[i-40]==41*3600]);dates=ts[t+1];mask=dates<1572566400;assert 0<len(t[~mask])<1424 and 0<mask.sum()<1424
    rng=np.random.default_rng(20261227);nte=int((~mask).sum());td=dates[~mask];segments=np.split(np.arange(nte),np.flatnonzero(np.diff(td)!=3600)+1);bb=[]
    for seg in segments:
        n=len(seg);starts=rng.integers(0,n,size=(1000,math.ceil(n/24)));bb.append(seg[(starts[:,:,None]+np.arange(24))%n].reshape(1000,-1)[:,:n])
    ix=np.concatenate(bb,axis=1)
    out=[]
    for i,asset in enumerate(["BTCUSD","ZECBTC"]):
        f=np.array([features(d,int(v),i) for v in t]);y=(d[i,t+1]>d[i,t]).astype(int);ty=y[mask];ey=y[~mask];tf=f[mask];ef=f[~mask];prior=ty.mean();ln=np.bincount(tf[:,0],minlength=2);lk=np.bincount(tf[:,0],weights=ty,minlength=2);pred=[];fallback=[]
        for j in range(6):
            n=np.bincount(tf[:,j],minlength=16);k=np.bincount(tf[:,j],weights=ty,minlength=16);a=ef[:,j];b=ef[:,0]
            p=np.where(n[a]>=20,(k[a]+1)/(n[a]+2),np.where(ln[b]>=20,(lk[b]+1)/(ln[b]+2),prior));pred.append((p>prior).astype(int));fallback.append(int((n[a]<20).sum()))
        yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);res=[]
        for j,name in enumerate(["LAST","OWN","OTHER","DETAIL","LAG","OTHER-ONLY"]):
            q=pred[j];vs={}
            for k,base in [(0,"LAST"),(1,"OWN")]:
                delta=(q==ey).astype(int)-(pred[k]==ey).astype(int);b=delta[ix];ds=((b*(yb==0)).sum(axis=1)/n0+(b*(yb==1)).sum(axis=1)/n1)/2
                mass=float(np.mean([np.mean(q[ey==v]!=pred[k][ey==v]) for v in (0,1)]));oracle=float(np.mean([np.mean(delta[ey==v]==1) for v in (0,1)]))
                vs[base]={"delta":ba(ey,q)-ba(ey,pred[k]),"lower":float(np.sort(ds)[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((q!=pred[k]).sum()),"changed_mass":mass,"actual_oracle_repair_mass":oracle}
            res.append({"name":name,"ba":ba(ey,q),"fallback":fallback[j],"vs":vs})
        out.append({"target":asset,"results":res})
    return {"fixtures":"PASS","train":int(mask.sum()),"test":nte,"source_rows":len(ts),"dev_segments":[len(s) for s in segments],"btc_hashes":BTC_HASHES,"zec_hashes":h,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==3
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
