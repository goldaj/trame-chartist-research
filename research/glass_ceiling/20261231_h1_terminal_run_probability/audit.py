"""Diagnostic probability scores of frozen H1 categorical models. No new classifier."""
import sys,os,importlib.util,math,json
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from pathlib import Path
src=Path(sys.argv[1])
sp=importlib.util.spec_from_file_location("parent",src)
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
rows=m.read(sys.argv[2:]);ts=sorted(rows)
stamp=lambda a,b:int(m.dt.datetime(a,b,1,tzinfo=m.dt.timezone.utc).timestamp())
segments=[];seg=[]
for t in ts:
    if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
    seg.append(t)
if seg:segments.append(seg)
bases=[];prefix=0
for seg in segments:
    z=[rows[t] for t in seg]
    for i in range(128,len(seg)-1):
        f=m.features(z,i)
        if i%31==0:assert f==m.features(z[:i+1],i);prefix+=1
        bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),f))
def split(lo,hi):
    b=[z for z in bases if lo<=z[0]<hi]
    return np.array([z[1] for z in b]),np.array([z[2] for z in b])
y,x=split(0,stamp(2018,7));cy,cx=split(stamp(2018,7),stamp(2019,1))
assert len(y)==4215 and len(cy)==4416
def fit(y,x,j,k):
    c=np.stack([np.bincount(x[y==b,j],minlength=k) for b in (0,1)])
    n=np.bincount(y,minlength=2)
    f=(c+4/k)/(n[:,None]+4)
    p=f[1]/(f[1]+f[0]);assert np.all((0<p)&(p<1))
    return p,np.min(c,axis=0)>=5
mod=[fit(y,x,j,k) for j,k in enumerate(m.KEYS)]
cal=[fit(cy,cx,j,k) for j,k in enumerate(m.KEYS)]
out=[]
for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
    ty,tx=split(lo,hi);n=len(ty);assert n==1335
    P=[p[tx[:,j]] for j,(p,s) in enumerate(mod)]
    for j in range(2,len(P)):P[j]=np.where(mod[j][1][tx[:,j]],P[j],P[0])
    rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
    yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1)
    def mean(z):return float((z[ty==0].mean()+z[ty==1].mean())/2)
    def lower(z):
        d=z[ix];a=.5*((d*(yy==0)).sum(axis=1)/n0+(d*(yy==1)).sum(axis=1)/n1)
        return float(np.sort(a)[50])
    def metrics(p):
        return [(p-ty)**2,-np.where(ty>0,np.log(p),np.log1p(-p))]
    L=[metrics(p) for p in P]
    r=[]
    for j,(name,p) in enumerate(zip(m.NAMES,P)):
        def gain(k2):
            return [dict(mean=mean(a-b),lower=lower(a-b),byClass=[float((a-b)[ty==z].mean()) for z in (0,1)]) for a,b in zip(L[k2],L[j])]
        a=(p>.5).astype(int);b=(P[0]>.5).astype(int)
        cprob=cal[j][0][tx[:,j]]
        supported=mod[j][1][tx[:,j]] & cal[j][1][tx[:,j]]
        if j>=4:assert np.array_equal(a,b) and supported.all()
        item=dict(name=name,ba=mean(a==ty),brier=mean(L[j][0]),logloss=mean(L[j][1]),probChanged=int((np.abs(p-P[0])>1e-12).sum()),meanAbsShift=float(np.abs(p-P[0]).mean()),vsLAST=gain(0),vsCOUNT=gain(1),CALdirectionDisagree=int(((cprob>.5)!=(p>.5))[supported].sum()),dual=int(supported.sum()))
        if j>=4:item["vsMatched"]=gain(j+1 if j%2==0 else j-1)
        r.append(item)
    out.append(dict(n=n,window=k,results=r))
print(json.dumps(dict(prefix=prefix,train=len(y),cal=len(cy),windows=out),sort_keys=True,indent=2))
