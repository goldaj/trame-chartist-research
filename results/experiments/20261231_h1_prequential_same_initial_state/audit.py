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

# All choices fixed before scoring. Two disjoint windows reset to same TRAIN+CAL.
# Every target is scored before its observed label updates the counts.
names=m.NAMES
def state(y,x):
    return [np.stack([np.bincount(x[y==b,j],minlength=k) for b in (0,1)]) for j,k in enumerate(m.KEYS)]
def predict(counts,row):
    ans=[]
    for j,k in enumerate(m.KEYS):
        c=counts[j];n=c.sum(axis=1);p=(c[:,row[j]]+4/k)/(n+4)
        ans.append(int(p[1]>p[0]) if j<2 or min(c[:,row[j]])>=5 else ans[0])
    return np.array(ans,dtype=int)
def evaluate(counts,tx,ty,expand):
    c=[z.copy() for z in counts];out=[]
    for row,z in zip(tx,ty):
        out.append(predict(c,row))
        if expand:
            for j in range(len(c)):c[j][z,row[j]]+=1
    return np.array(out).T
train=state(y,x);ext=state(np.r_[y,cy],np.vstack([x,cx]))
out=[]
for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
    ty,tx=split(lo,hi);n=len(ty);assert n==1335
    T=evaluate(train,tx,ty,False);F=evaluate(ext,tx,ty,False);A=evaluate(ext,tx,ty,True)
    assert np.array_equal(A[:,0],F[:,0])
    changed=ty.copy();changed[0]=1-changed[0];assert np.array_equal(evaluate(ext,tx[:1],changed[:1],True)[:,0],A[:,0])
    for end in (7,55,399,1000):assert np.array_equal(evaluate(ext,tx[:end],ty[:end],True),A[:,:end])
    rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
    yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1)
    def mean(z):return float((z[ty==0].mean()+z[ty==1].mean())/2)
    def lower(z):
        d=z[ix];a=.5*((d*(yy==0)).sum(axis=1)/n0+(d*(yy==1)).sum(axis=1)/n1)
        return float(np.sort(a)[50])
    def comp(a,b):
        d=(a==ty).astype(int)-(b==ty).astype(int)
        return dict(delta=mean(d),lower=lower(d),repairs=int((d==1).sum()),harms=int((d==-1).sum()),byClass=[dict(R=int(((d==1)&(ty==i)).sum()),D=int(((d==-1)&(ty==i)).sum())) for i in (0,1)])
    r=[]
    for j,name in enumerate(names):
        r.append(dict(name=name,train=mean(T[j]==ty),extended=mean(F[j]==ty),online=mean(A[j]==ty),onlineAbsLower=lower((A[j]==ty).astype(int)),extension=comp(F[j],T[j]),feedback=comp(A[j],F[j]),onlineVsLAST=comp(A[j],A[0]),onlineVsCOUNT=comp(A[j],A[1])))
    out.append(dict(n=n,window=k,results=r))
print(json.dumps(dict(prefix=prefix,train=len(y),cal=len(cy),windows=out),sort_keys=True,indent=2))
