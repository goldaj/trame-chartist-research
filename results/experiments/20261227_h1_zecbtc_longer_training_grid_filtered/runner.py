import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math, zipfile, csv, io
from pathlib import Path
BTC_HASHES={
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
ZEC_EXPECTED={"ZECBTC-1h-2019-08.zip":"407aad50f44a74f5a615531fc96c180048dcadf03614cf039b8048e07ebb1a51","ZECBTC-1h-2019-09.zip":"81def571f13ed0815cb96c51a8e6164c29b59a64f93ce748ca4b64354886aab5","ZECBTC-1h-2019-11.zip":"aa840113fea7cbf4bbd9eca015eb8350ba754998a3b3006b500a6ffd3fc63cad","ZECBTC-1h-2019-12.zip":"900087804403bfa091eab70225f783a93ed7ee47b049a2507d51bc7d5fb26346"}
ZEC_2018_EXPECTED={"ZECBTC-1h-2018-01.zip":"f111a66c97970acf2debe56c66d9c57d931e2412853b4addf2a0733b1c663505","ZECBTC-1h-2018-02.zip":"68164b018be7ef237cd16aaf37f2f9781a166c588a4fa5fd4b257564280d93d2","ZECBTC-1h-2018-03.zip":"7ebbb2621b8f71abb6f460da6bbbfcee1c25cae1f53ccbe7d7e3ca87bdd467aa","ZECBTC-1h-2018-04.zip":"614a8b3b87d72561eb40bbfcdb9bb6808e90697f2d3c1a4635d324eab117c01e","ZECBTC-1h-2018-05.zip":"dffee8562756f2b15b9e7e3588971daa498db5c47bf2a2d23643adf880016a0c","ZECBTC-1h-2018-06.zip":"ed67adca935862a13445fdc071c254ebdbd730ac3c29d44abc72401b52668ad3","ZECBTC-1h-2018-07.zip":"7f52987fa017e85fc2d1b997309e748fe1f2f41b32b585ec8b263a3b11d95474","ZECBTC-1h-2018-08.zip":"126180217c3ffa9c7ecdba0578326b7c97fbc6a3a82ea293983a931f935042ce","ZECBTC-1h-2018-09.zip":"7dee4211658e9034726883ba1174fec2621cc20170c08559422ebd9fe794b3c5","ZECBTC-1h-2018-10.zip":"3941a506e6daa3eeb7ed763328448f3d06360089c31a712c38d193f5c00a10d9","ZECBTC-1h-2018-11.zip":"404e689a768e1eba56dbdbbdbe08f8f5886fb7c09a22bd2a23172dba71f3d33a","ZECBTC-1h-2018-12.zip":"6f1c61cda434ee445053b030b75e68b85ccd7ac3434155ca0abe2ce429ed9a7e"}
MISSING={"2019-08":8,"2019-09":0,"2019-11":4,"2019-12":0}
def read(roots):
    ts=[];btc=[];zt=[];zec=[];hashes={};missing={}
    for month,h in BTC_HASHES.items():
        y,m=map(int,month.split("-"));start=int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,m)[1]*24
        br=roots[3 if y==2019 else 0 if m<=6 else 1 if m<=9 else 2];raw=(Path(br)/(month+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
        a=json.loads(raw)["data"];assert a["pair"]=="BTC/USD" and len(a["ohlc"])==n
        for i,r in enumerate(a["ohlc"]):
            t=int(r["timestamp"]);assert t==start+i*3600
            o,hi,lo,c,v=[float(r[k]) for k in ("open","high","low","close","volume")];assert 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and all(map(math.isfinite,(o,hi,lo,c,v)))
            ts.append(t);btc.append(c)
        name=f"ZECBTC-1h-{month}.zip";zr=roots[4 if y==2018 else 5];raw=(Path(zr)/name).read_bytes();parts=(Path(zr)/(name+".CHECKSUM")).read_text().split();assert len(parts)==2 and parts[1]==name
        h=hashlib.sha256(raw).hexdigest();assert h==parts[0] and h==(ZEC_2018_EXPECTED[name] if y==2018 else ZEC_EXPECTED[name]);hashes[name]=h
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert z.namelist()==[name[:-4]+".csv"];a=list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())))
        assert 0<len(a)<=n and (month not in MISSING or len(a)==n-MISSING[month]);before=len(zt)
        for i,r in enumerate(a):
            assert len(r)==12
            t=int(r[0])
            if not (start*1000<=t<(start+n*3600)*1000 and t%3600000==0 and int(r[6])==t+3600000-1):continue
            o,hi,lo,c,v=map(float,r[1:6]);assert 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and all(map(math.isfinite,(o,hi,lo,c,v)));zt.append(t//1000);zec.append(c)
        missing[month]=n-(len(zt)-before)
    assert len(zt)==11569
    assert len(ts)==11688 and len(set(ts))==11688 and len(set(zt))==len(zt) and zt==sorted(zt) and set(zt)<=set(ts); common=dict(zip(ts,btc));return np.array(zt),np.array([[common[t] for t in zt],zec]),hashes,missing
def state(c,t):
    r=np.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]))
    return 2*int(r>0)+int(abs(r)>=np.median(h))
def features(d,t,i):
    a=state(d[i],t);b=state(d[1-i],t-1);lag=state(d[1-i],t-8)
    return [a//2,a,2*(a//2)+b//2,a*4+b,a*4+lag,b//2]
def ba(y,p):return float(np.mean([np.mean(p[y==k]==k) for k in (0,1)]))
def run(roots):
    ts,d,h,missing=read(roots)
    fix=d[:,:100].copy();f=features(fix,50,0);fix[1,50:]*=7;fix[0,51:]*=2;assert features(fix,50,0)==f
    t=np.array([i for i in range(40,len(ts)-1) if ts[i+1]-ts[i-40]==41*3600]);dates=ts[t+1];old=dates<1546300800;short=(dates>=1546300800)&(dates<1572566400);test=dates>=1572566400;assert short.sum()==1374 and test.sum()==1337 and old.sum()>=short.sum()
    match=np.flatnonzero(old)[-int(short.sum()):];masks=[np.flatnonzero(short),np.flatnonzero(old|short),match]
    rng=np.random.default_rng(20261227);nte=int(test.sum());td=dates[test];segments=np.split(np.arange(nte),np.flatnonzero(np.diff(td)!=3600)+1);bb=[]
    for seg in segments:
        n=len(seg);starts=rng.integers(0,n,size=(1000,math.ceil(n/24)));bb.append(seg[(starts[:,:,None]+np.arange(24))%n].reshape(1000,-1)[:,:n])
    ix=np.concatenate(bb,axis=1);out=[]
    for i,asset in enumerate(["BTCUSD","ZECBTC"]):
        f=np.array([features(d,int(v),i) for v in t]);y=(d[i,t+1]>d[i,t]).astype(int);ey=y[test];ef=f[test];yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);ref=None
        for mode,mask in zip(["SHORT","LONG","MATCH"],masks):
            ty=y[mask];tf=f[mask];prior=ty.mean();ln=np.bincount(tf[:,0],minlength=2);lk=np.bincount(tf[:,0],weights=ty,minlength=2);pred=[];fallback=[]
            for j in range(6):
                n=np.bincount(tf[:,j],minlength=16);k=np.bincount(tf[:,j],weights=ty,minlength=16);a=ef[:,j];b=ef[:,0]
                pr=np.where(n[a]>=20,(k[a]+1)/(n[a]+2),np.where(ln[b]>=20,(lk[b]+1)/(ln[b]+2),prior));pred.append((pr>prior).astype(int));fallback.append(int((n[a]<20).sum()))
            if ref is None:ref=pred
            if mode=="SHORT" and i==0:assert abs(ba(ey,pred[0])-.56480117820324)<1e-12 and abs(ba(ey,pred[3])-.5706921944035346)<1e-12
            res=[]
            for j,name in enumerate(["LAST","OWN","OTHER","DETAIL","LAG","OTHER-ONLY"]):
                q=pred[j];vs={}
                for bp,base in [(pred[0],"LAST"),(ref[j],"SHORT")]:
                    delta=(q==ey).astype(int)-(bp==ey).astype(int);b=delta[ix];ds=((b*(yb==0)).sum(axis=1)/n0+(b*(yb==1)).sum(axis=1)/n1)/2
                    mass=float(np.mean([np.mean(q[ey==v]!=bp[ey==v]) for v in (0,1)]));oracle=float(np.mean([np.mean(delta[ey==v]==1) for v in (0,1)]))
                    vs[base]={"delta":ba(ey,q)-ba(ey,bp),"lower":float(np.sort(ds)[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((q!=bp).sum()),"changed_mass":mass,"actual_oracle_repair_mass":oracle}
                res.append({"name":name,"ba":ba(ey,q),"fallback":fallback[j],"vs":vs})
            out.append({"target":asset,"train_mode":mode,"train_n":len(mask),"results":res})
    return {"fixtures":"PASS","train_2018":int(old.sum()),"test":nte,"source_rows":len(ts),"dev_segments":[len(s) for s in segments],"btc_hashes":BTC_HASHES,"zec_hashes":h,"missing":missing,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
