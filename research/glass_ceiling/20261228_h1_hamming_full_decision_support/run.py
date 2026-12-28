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




def diffuse(f,d,lam,skip=-1):
    a=f.copy()
    for j in range(d):
        if j==skip:continue
        bit=1<<j;i=np.arange(len(a));i=i[(i&bit)==0];x=a[i].copy();y=a[i|bit].copy();a[i]=x+lam*y;a[i|bit]=y+lam*x
    return a
def fixture():
    checks=0
    for d in range(1,7):
        n=1<<d;f=np.array([(i*7+3)%11 for i in range(n)],dtype=float)
        for lam in (.25,.5):
            for skip in (-1,d-1):
                a=diffuse(f,d,lam,skip)
                for i in range(n):
                    z=sum(v*lam**(i^j).bit_count() for j,v in enumerate(f) if skip<0 or ((i^j)&(1<<skip))==0)
                    assert abs(a[i]-z)<1e-10;checks+=1
    return checks

def run(roots):
    fixtures=fixture();HASHES.update({})
    for k in list(HASHES):
        if not k.startswith("2018-"):del HASHES[k]
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];v=w[:,3];rg=np.log(w[:,1]/w[:,0]);r=np.r_[0,np.diff(np.log(c))];sg=np.r_[0,(np.diff(c)>0).astype(int)]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    idx=np.array([i for i in range(33,len(ts)-1) if ts[i+1]-ts[i-33]==34*3600]);tt=ts[idx+1];y=sg[idx+1];last=sg[idx]
    key=[];rev=[]
    for i in idx:
        s=sg[i-7:i];word=int(np.dot(s,2**np.arange(6,-1,-1)));rw=int(np.dot(s[::-1],2**np.arange(6,-1,-1)));cand=8*int(abs(r[i])>np.median(abs(r[i-32:i])))+4*int(v[i]>np.median(v[i-32:i]))+2*int(rg[i]>np.median(rg[i-32:i]))+int(c[i]>(w[i,0]+w[i,1])/2)
        key.append(16*(2*word+sg[i])+cand);rev.append(16*(2*rw+sg[i])+cand)
    key=np.array(key);rev=np.array(rev)
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)

    assert len(tr)==8726 and len(tr)==len(key)
    n=np.bincount(y[tr],minlength=2);lastcounts=np.stack([np.bincount(last[tr][y[tr]==a],minlength=2)*1024+1 for a in range(2)])
    # LAST uses its original prior mass 2 per cell, not 1/1024.
    lf=np.stack([np.bincount(last[tr][y[tr]==a],minlength=2)+2 for a in range(2)]);ld=lf[1]*lf[0].sum()>lf[0]*lf[1].sum()
    assert np.array_equal(ld,np.array([True,False]))
    fs=np.stack([np.bincount(key[tr][y[tr]==a],minlength=4096).astype(np.int64)*1024+1 for a in range(2)])
    def exact(a,p,q,skip=-1):
        a=a.copy()
        for j in range(12):
            if j==skip:continue
            bit=1<<j;i=np.arange(len(a));i=i[(i&bit)==0];x=a[i].copy();y=a[i|bit].copy();a[i]=q*x+p*y;a[i|bit]=q*y+p*x
        return a
    keys=np.arange(4096);baseline=ld[(keys>>4)&1];out=[]
    for name,p,q,skip in [("LOOKUP",0,1,-1),("DIFF25",1,4,-1),("DIFF50",1,2,-1),("LOCK25",1,4,4),("LOCK50",1,2,4)]:
        f=np.stack([exact(a,p,q,skip) for a in fs]);nn=f.sum(axis=1)
        # use Python integers for cross products; int64 might overflow.
        dif=[int(v)*int(nn[0])-int(u)*int(nn[1]) for u,v in zip(f[0],f[1])];d0=np.array([v>0 for v in dif])
        aligned=np.array([float(dif[i])/(int(f[1,i])*int(nn[0])+int(f[0,i])*int(nn[1]))*(1 if baseline[i] else -1) for i in keys])
        seen=np.bincount(key[tr],minlength=4096)>0;dec=d0!=baseline
        probs=np.array([float(int(f[1,i])*int(nn[0]))/(int(f[1,i])*int(nn[0])+int(f[0,i])*int(nn[1])) for i in keys])
        fd=fs.astype(float) if name=="LOOKUP" else np.stack([diffuse(a.astype(float),12,p/q,skip) for a in fs]);fd/=fd.sum(axis=1,keepdims=True)
        assert np.allclose(probs,fd[1]/fd.sum(axis=0),atol=1e-14)
        out.append(dict(name=name,nominal_flips=int(dec.sum()),seen_flips=int((dec&seen).sum()),unseen_flips=int((dec&~seen).sum()),minimum_aligned_margin=float(aligned.min()),minimum_abs_margin=float(np.min(np.abs(aligned))),ties=sum(v==0 for v in dif),train_cases_flipped=int(dec[key[tr]].sum())))
    return dict(fixtures=fixtures,train=len(tr),seen=int(seen.sum()),legal_upper=4096,modes=out,hashes=HASHES)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
