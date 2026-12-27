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
            rows[t]=(c,v)
    return rows
def emit(h,now):
    if any(v<=0 for _,v in h):return None
    x=np.log(np.array([c for c,v in h])/now);v=np.array([v for c,v in h]);tot=v.sum()
    return int(x.mean()<0),int(np.dot(x,v)/tot<0),int(np.dot(x,v[::-1])/tot<0),int(np.dot(x,np.roll(v,-1))/tot<0)
f=[(2 if i==19 else 1,100 if i==19 else 1) for i in range(20)]
assert emit(f,1.2)[:3]==(1,0,1) and emit([(3*c,7*v) for c,v in f],3*1.2)==emit(f,1.2)
def run(roots):
    rows=read(roots);ts=sorted(rows);S={}
    for t in ts:
        h=[rows.get(t-3600*i) for i in range(20,0,-1)]
        if all(x is not None for x in h):
            v=emit(h,rows[t][0])
            if v is not None:S[t]=v
    cases=[]
    for t in ts:
        if t not in S or t-3600 not in S or t+3600 not in rows:continue
        e,w,r,o=S[t];le,lw,_,_=S[t-3600]
        now=int(rows[t][0]>rows[t-3600][0]);y=int(rows[t+3600][0]>rows[t][0])
        cases.append((t+3600,y,w,e,r,o,[now,now*2+e,now*2+w,now*2+r,now*2+o,now*4+2*e+w,now*4+2*lw+w,now*4+2*le+e]))
    tr=[x for x in cases if x[0]<1546300800];te=[x for x in cases if x[0]>=1546300800]
    yt=np.array([x[1] for x in tr]);y=np.array([x[1] for x in te])
    kt=np.array([x[6] for x in tr]);ke=np.array([x[6] for x in te]);dtv=np.array([x[0] for x in te]);assert len(tr)>0 and len(te)>0
    names=["LAST","E","W","REV","ROT","BOTH","W-CROSS","E-CROSS"];sizes=[2,4,4,4,4,8,8,8]
    rng=np.random.default_rng(20261227);parts=[]
    # Only resample genuinely consecutive target blocks, not across gaps caused by source or zero volume.
    cut=np.r_[0,np.flatnonzero(np.diff(dtv)!=3600)+1,len(dtv)]
    for b,z in zip(cut[:-1],cut[1:]):
        n=z-b;ix=(rng.integers(0,n,(1000,math.ceil(n/24),1))+np.arange(24)[None,None,:])%n
        parts.append(b+ix.reshape(1000,-1)[:,:n])
    ix=np.concatenate(parts,axis=1)
    def fit(x,z,k):
        f=np.stack([np.bincount(x[yt==a],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
        return (f[1,z]>f[0,z]).astype(int)
    dec=[fit(kt[:,j],ke[:,j],sz) for j,sz in enumerate(sizes)]
    def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
    def cmp(a,b):
        diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
        bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
        return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
    assert np.all(np.diff(dtv)>0)

    # Influence-function variance for balanced accuracy; labels and predictions stay private.
    def infl(x):
        out=np.zeros(len(y));n=len(y)
        for k in [0,1]:
            m=y==k;out[m]=.5*(x[m]-x[m].mean())/(m.sum()/n)
        assert abs(out.mean())<1e-12
        return out
    def hac(x,L):
        z=infl(x);v=float(np.dot(z,z)/len(z));total=v
        for lag in range(1,L+1):
            cov=sum(float(np.dot(z[b+lag:e],z[b:e-lag])) for b,e in zip(cut[:-1],cut[1:]) if e-b>lag)/len(z)
            total+=2*(1-lag/(L+1))*cov
        assert total>=-1e-12
        return dict(iid_se=math.sqrt(v/len(z)),hac_se=math.sqrt(max(0,total)/len(z)),variance_ratio=total/v if v>0 else None,effective_n=len(z)*v/total if total>1e-20 else None)
    diag=[]
    for j in [0,6,7]:
        x=(dec[j]==y).astype(int);diff=x-(dec[0]==y).astype(int)
        sens=[]
        for B in [1,24,168]:
            rg=np.random.default_rng(20261227+B);parts=[]
            for b,e in zip(cut[:-1],cut[1:]):
                nn=e-b;ii=(rg.integers(0,nn,(1000,math.ceil(nn/B),1))+np.arange(B)[None,None,:])%nn
                parts.append(b+ii.reshape(1000,-1)[:,:nn])
            jj=np.concatenate(parts,axis=1);yy=y[jj];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0)
            def vals(a):
                aa=a[jj];bb=.5*((aa*(yy==0)).sum(axis=1)[ok]/n0[ok]+(aa*(yy==1)).sum(axis=1)[ok]/n1[ok]);return float(np.sort(bb)[int(.05*len(bb))])
            sens.append(dict(block=B,absolute_lower=vals(x),delta_lower=vals(diff)))
        diag.append(dict(name=names[j],absolute_hac=[dict(lag=L,**hac(x,L)) for L in [24,168]],delta_hac=[dict(lag=L,**hac(diff,L)) for L in [24,168]],sensitivity=sens))

    return dict(diagnostics=diag,fixtures="PASS",train=len(tr),test=len(te),blocks=[int(z-b) for b,z in zip(cut[:-1],cut[1:])],w_count=sum(x[2] for x in te),discordE=sum(x[2]!=x[3] for x in te),discordREV=sum(x[2]!=x[4] for x in te),discordROT=sum(x[2]!=x[5] for x in te),results=[dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsE=cmp(dec[j],dec[1]),vsREV=cmp(dec[j],dec[3]),vsECROSS=cmp(dec[j],dec[7])) for j,n in enumerate(names)])
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),indent=2))
