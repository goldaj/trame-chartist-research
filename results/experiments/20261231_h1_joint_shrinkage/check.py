"""H1: preregistered contacts with seven prior midpoint levels vs seven prior closes."""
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
            from decimal import Decimal
            vals=[Decimal(str(z[k]))*100_000_000 for k in ("open","high","low","close")]
            assert all(v==v.to_integral_value() for v in vals)
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]),Decimal(str(z['volume'])))
    return rows




















NAMES=[a+"-"+b for b in ["FROZEN","ONLINE","ROLL720"] for a in ["FACT","SHR25","SHR50","JOINT"]]
def ret(rs,j):
    d=rs[j][0]-rs[j-1][0];a=abs(d)*10**6;b=rs[j-1][0]
    return (int(d>0)-int(d<0))*max(int(d!=0),(2*a+b)//(2*b))
def run(roots):
    from collections import deque
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    bases=[];pre=0
    for seg in segments:
        rs=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            v=tuple(abs(ret(rs,j)) for j in range(i-2,i+1))
            if i%31==0:assert v==tuple(abs(ret(rs[:i+1],j)) for j in range(i-2,i+1));pre+=1
            bases.append((seg[i+1],int(rs[i+1][0]>rs[i][0]),int(rs[i][0]>rs[i-1][0]),abs(ret(rs,i+1)),v))
    tr=[z for z in bases if z[0]<stamp(2018,7)];cal=[z for z in bases if stamp(2018,7)<=z[0]<stamp(2019,1)]
    assert len(tr)==4215 and len(cal)==4416
    vals=sorted(z[3] for z in tr);cuts=[vals[(len(vals)*k)//5] for k in range(1,5)];med=vals[len(vals)//2];assert len(set(cuts))==4
    def encode(z):
        return sum(x>med for x in z[4]),int(np.searchsorted(cuts,z[3],side="right"))
    counts=np.zeros((2,2),int)
    for z in tr:counts[z[1],z[2]]+=1
    d=(counts[1]+2)/(counts[1].sum()+4)>(counts[0]+2)/(counts[0].sum()+4)
    def predict(history,test,kind):
        roll="ROLL720" in kind;up="ONLINE" in kind or roll;w={"FACT":0,"SHR25":.25,"SHR50":.5,"JOINT":1}[kind.split("-")[0]]
        hist=deque(history[-720:] if roll else history)
        cm=np.zeros((4,2,5),int)
        def enc(z):k,y=encode(z);return k,z[1],y
        for z in hist:k,s,y=enc(z);cm[k,s,y]+=1
        out=[]
        for z in test:
            k,s,y=enc(z);q=cm[k]+.5;p=q/q.sum()
            p=(1-w)*np.outer(p.sum(axis=1),p.sum(axis=0))+w*p
            out.append(p.tolist())
            if up:
                cm[k,s,y]+=1;hist.append(z)
                if roll and len(hist)>720:
                    kk,ss,yy=enc(hist.popleft());cm[kk,ss,yy]-=1
            assert np.all(cm>=0)
        return np.array(out)
    out=[];history=tr+cal
    for j,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=[z for z in bases if lo<=z[0]<hi];assert len(te)==1335
        y=np.array([encode(z)[1] for z in te]);sign=np.array([z[1] for z in te]);pr=np.array([d[z[2]] for z in te]);n=len(te)
        BA=lambda x:float(.5*(x[sign==0].mean()+x[sign==1].mean()))
        rng=np.random.default_rng(20261230+j);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        scores=[];losses=[];prob=[];tokens=[];direction=[];prior=(sum(z[1] for z in history)+1)/(len(history)+2)
        def cmp(v,b):
            dd=v.astype(int)-b.astype(int);return dict(delta=float(dd.mean()),lower=float(np.sort(dd[ix].mean(axis=1))[50]),R=int((dd==1).sum()),D=int((dd==-1).sum()))
        for k,name in enumerate(NAMES):
            p=predict(history,te,name);assert np.allclose(p.sum(axis=(1,2)),1) and np.all(p>0)
            assert np.array_equal(p[:25],predict(history,te[:25],name))
            zz=list(te);z=list(zz[0]);z[3]=z[3]+1000000;z[1]=1-z[1];zz[0]=tuple(z)
            assert np.array_equal(p[0],predict(history,zz[:1],name)[0])
            amp=p.sum(axis=1);dr=p.sum(axis=2);jointToken=p.reshape(n,10).argmax(axis=1)==sign*5+y
            raw=dr[:,1]>.5+1e-12;balanced=dr[:,1]>prior+1e-12
            cdf=amp.cumsum(axis=1)[:,:4];trg=y[:,None]<=np.arange(4);loss=((cdf-trg)**2).mean(axis=1);log=-np.log(p[np.arange(n),sign,y])
            token=(amp.argmax(axis=1)==y)
            r=dict(name=name,brier=float(loss.mean()),jointLogloss=float(log.mean()),amplitudeExact=float(token.mean()),jointExact=float(jointToken.mean()),directionBA=BA(balanced==sign),rawDirectionBA=BA(raw==sign),fixedLAST=BA(pr==sign),fixedLASTJointExact=float((token&(pr==sign)).mean()))
            if k%4:
                b=k-k%4
                assert np.allclose(p.sum(axis=1),prob[b].sum(axis=1),atol=1e-12,rtol=0) and np.allclose(p.sum(axis=2),prob[b].sum(axis=2),atol=1e-12,rtol=0)
                assert np.array_equal(balanced,direction[b]);assert np.array_equal(raw,prob[b].sum(axis=2)[:,1]>.5+1e-12)
                r["vsFactor"]=cmp(jointToken,tokens[b]);dd=losses[b]-log;r["logGainVsFactor"]=float(dd.mean());r["logLowerVsFactor"]=float(np.sort(dd[ix].mean(axis=1))[50])
            prob.append(p);losses.append(log);tokens.append(jointToken);direction.append(balanced);scores.append(r)
        out.append(dict(window=["2019AugSep","2019NovDec"][j],n=n,scores=scores))
    return dict(train=len(tr),cal=len(cal),prefix=pre,cuts=cuts,median=med,windows=out,hashes=HASHES)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
