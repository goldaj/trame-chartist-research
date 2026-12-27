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
    b=sorted(h,key=lambda x:(x[0],x[3]));v=0 if now[0]<=b[19][0] else (1 if now[0]<=b[39][0] else 2)
    s=int(now[1]>np.median([x[1] for x in b[20*v:20*v+20]]))
    return v,s,int(now[1]>np.median([x[1] for x in h])),int(now[2]>np.median([x[2] for x in h]))
f=[(float(i),float(i+1),1.,i) for i in range(60)]
assert emit(f,(45,55,0,60))==(2,1,1,0) and emit(f,(45,40,0,60))==(2,0,1,0)
assert emit([(e+3,a,r/20,t) for e,a,r,t in f],(48,55,0,60))==emit(f,(45,55,0,60))
def run(roots):
    rows=read(roots);ts=sorted(rows);S={};bars={}
    for t in ts:
        c,v=rows[t]
        if t-3600 in rows and v>0:
            mag=abs(math.log(c/rows[t-3600][0]));bars[t]=(math.log(c*v),mag,mag/(c*v),t)
    for t in ts:
        his=[bars.get(t-3600*i) for i in range(60,0,-1)]
        if t in bars and all(x is not None for x in his):S[t]=emit(his,bars[t])
    cases=[]
    for t in ts:
        if t not in S or t-7200 not in S or t+3600 not in rows:continue
        v,s,a,r=S[t];lag=S[t-7200][1]
        now=int(rows[t][0]>rows[t-3600][0]);y=int(rows[t+3600][0]>rows[t][0])
        cases.append((t+3600,y,s,a,r,lag,[now,now*2+a,now*3+v,now*2+r,now*2+s,now*6+3*a+v,now*2+lag,now*6+3*s+v]))
    tr=[x for x in cases if x[0]<1546300800];te=[x for x in cases if x[0]>=1546300800]
    yt=np.array([x[1] for x in tr]);y=np.array([x[1] for x in te])
    kt=np.array([x[6] for x in tr]);ke=np.array([x[6] for x in te]);dtv=np.array([x[0] for x in te]);assert len(tr)>0 and len(te)>0
    names=["LAST","A","V","R","S","AV","S-LAG","S-V"];sizes=[2,4,6,4,4,12,4,12]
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

    def info(key,n):
        ct=np.stack([np.bincount(key[y==a],minlength=n) for a in range(2)]).astype(float);ct/=2*np.bincount(y,minlength=2)[:,None]
        per=n//2;I=0.;coarse=0.;fine=float(ct.max(axis=0).sum())
        for z in range(2):
            sub=ct[:,z*per:(z+1)*per];pz=sub.sum(axis=1);m=pz.sum()
            coarse+=pz.max()
            for u in range(per):
                px=sub[:,u];w=px.sum()
                if w>0:
                    for k in range(2):
                        if px[k]>0:I+=px[k]*math.log(px[k]*m/(w*pz[k]))
        gain=fine-coarse;assert I>=-1e-12 and gain>=-1e-12 and gain<=math.sqrt(max(0,I)/2)+1e-10
        return dict(I=I,coarseBA=coarse,fineBA=fine,gain=gain)
    prng=np.random.default_rng(20261227+431*2019)
    gr=[np.arange(b,z)[ke[b:z,0]==s] for b,z in zip(cut[:-1],cut[1:]) for s in [0,1]]
    assert sorted(np.concatenate(gr).tolist())==list(range(len(te)))
    def loss(j):
        n=sizes[j];f=np.stack([np.bincount(kt[yt==a,j],minlength=n)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
        p=f[1,ke[:,j]]/(f[0,ke[:,j]]+f[1,ke[:,j]])
        return -np.log(np.where(y,p,1-p))
    baseLoss=loss(0);diag=[]
    for j in range(1,len(names)):
        key=ke[:,j];n=sizes[j];obs=info(key,n);perm=[];rot=[]
        for _ in range(200):
            a=key.copy();b=key.copy()
            for ii in gr:
                a[ii]=prng.permutation(key[ii]);b[ii]=np.roll(key[ii],prng.integers(0,len(ii)))
                assert np.array_equal(np.sort(a[ii]),np.sort(key[ii])) and np.array_equal(np.sort(b[ii]),np.sort(key[ii]))
            perm.append(info(a,n)["I"]);rot.append(info(b,n)["I"])
        l=loss(j);diff=baseLoss-l;yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
        bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
        diag.append(dict(name=names[j],observed=obs,perm95=float(np.sort(perm)[189]),rotation95=float(np.sort(rot)[189]),nllBase=ba(baseLoss),nll=ba(l),nllGain=ba(diff),nllGainLower=float(np.sort(bb)[int(.05*len(bb))])))

    return dict(diagnostics=diag,fixtures="PASS",train=len(tr),test=len(te),blocks=[int(z-b) for b,z in zip(cut[:-1],cut[1:])],s_count=sum(x[2] for x in te),discordA=sum(x[2]!=x[3] for x in te),discordR=sum(x[2]!=x[4] for x in te),discordL=sum(x[2]!=x[5] for x in te),results=[dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsAV=cmp(dec[j],dec[5])) for j,n in enumerate(names)])
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),indent=2))
