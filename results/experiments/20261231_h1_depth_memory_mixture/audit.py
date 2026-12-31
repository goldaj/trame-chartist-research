"""H1: depth in past price ranges/body and causal feedback at equal initial state."""
import sys,os,importlib.util,math,json
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from pathlib import Path
src=Path(sys.argv[1])
sp=importlib.util.spec_from_file_location("parent",src)
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
# Exact subset of frozen features, audited against the parent at every 31st origin.
ids=[0,1]+list(range(len(m.NAMES)-6,len(m.NAMES)))
keys=[m.KEYS[j] for j in ids];names=[m.NAMES[j] for j in ids]
def reduced(rs,i):
    v=[m.ret(rs,j) for j in range(i-7,i+1)];s=int(v[-1]>0);n=sum(z>0 for z in v)
    a=m.depth(rs[i-8:i],rs[i][0]);b=m.depth(rs[i-9:i-1],rs[i-1][0])
    return (s,9*s+n,*(5*s+m.dbucket(z) for k in range(3) for z in (a[k],b[k])))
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
        f=reduced(z,i)
        if i%31==0:
            full=m.features(z,i);assert f==tuple(full[j] for j in ids)==reduced(z[:i+1],i);prefix+=1
        bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),f))
def split(lo,hi):
    b=[z for z in bases if lo<=z[0]<hi]
    return np.array([z[1] for z in b]),np.array([z[2] for z in b])
y,x=split(0,stamp(2018,7));cy,cx=split(stamp(2018,7),stamp(2019,1))
assert len(y)==4215 and len(cy)==4416
def state(y,x):
    return [np.stack([np.bincount(x[y==b,j],minlength=k) for b in (0,1)]) for j,k in enumerate(keys)]
def predict(counts,row):
    ans=[]
    for j,k in enumerate(keys):
        c=counts[j];n=c.sum(axis=1);p=(c[:,row[j]]+4/k)/(n+4)
        ans.append(float(p[1]/p.sum()) if j<2 or min(c[:,row[j]])>=5 else ans[0])
    return np.array(ans,dtype=float)
from collections import deque
def evaluate(counts,tx,ty,expand,history=None,limit=None):
    c=[z.copy() for z in counts];out=[];queue=deque(history or [])
    for row,z in zip(tx,ty):
        out.append(predict(c,row))
        if expand:
            for j in range(len(c)):c[j][z,row[j]]+=1
            if limit:
                queue.append((row,z))
                if len(queue)>limit:
                    old,v=queue.popleft()
                    for j in range(len(c)): c[j][v,old[j]]-=1
                assert len(queue)==limit and all(np.min(v)>=0 and v.sum()==len(queue) for v in c)
    return np.array(out).T
train=state(y,x);ext=state(np.r_[y,cy],np.vstack([x,cx]));roll=state(cy[-720:],cx[-720:]);history=list(zip(cx[-720:],cy[-720:]))
def mix(A,B,w):
    return (1-w)*A+w*B
for a in (.01,.2,.5,.75,.99):
    for w in (.25,.5,.75):
        assert mix(a,a,w)==a or abs(mix(a,a,w)-a)<1e-14
        assert min(a,.4)-1e-12<=mix(a,.4,w)<=max(a,.4)+1e-12
        assert abs(mix(1-a,.6,w)-(1-mix(a,.4,w)))<1e-12
out=[]
for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
    ty,tx=split(lo,hi);n=len(ty);assert n==1335
    A=evaluate(ext,tx,ty,True);B=evaluate(roll,tx,ty,True,history,720)
    assert np.array_equal(A[:,0],predict(ext,tx[0])) and np.array_equal(B[:,0],predict(roll,tx[0]))
    changed=ty.copy();changed[0]=1-changed[0]
    assert np.array_equal(evaluate(ext,tx[:1],changed[:1],True)[:,0],A[:,0])
    assert np.array_equal(evaluate(roll,tx[:1],changed[:1],True,history,720)[:,0],B[:,0])
    for end in (7,55,399,1000):
        assert np.array_equal(evaluate(ext,tx[:end],ty[:end],True),A[:,:end])
        assert np.array_equal(evaluate(roll,tx[:end],ty[:end],True,history,720),B[:,:end])
        for w in (.25,.5,.75):
            assert np.array_equal(mix(A[:,:end],B[:,:end],w),mix(A,B,w)[:,:end])
    rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
    yy=ty[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1)
    def mean(z):return float((z[ty==0].mean()+z[ty==1].mean())/2)
    def lower(z):
        d=z[ix];a=.5*((d*(yy==0)).sum(axis=1)/n0+(d*(yy==1)).sum(axis=1)/n1)
        return float(np.sort(a)[50])
    def comp(a,b):
        d=((a>.5)==ty).astype(int)-((b>.5)==ty).astype(int)
        return dict(delta=mean(d),lower=lower(d),repairs=int((d==1).sum()),harms=int((d==-1).sum()),byClass=[dict(R=int(((d==1)&(ty==i)).sum()),D=int(((d==-1)&(ty==i)).sum())) for i in (0,1)])
    def losses(p):
        assert np.min(p)>0 and np.max(p)<1
        return (p-ty)**2,-np.log(np.where(ty==1,p,1-p))
    def proper(p,q):
        bp,np_=losses(p);bq,nq=losses(q)
        d=bq-bp;e=nq-np_
        return dict(brierGain=mean(d),brierLower=lower(d),logGain=mean(e),logLower=lower(e),probMAD=float(np.abs(p-q).mean()))
    parent=[dict(name=name,expand=mean((A[j]>.5)==ty),roll=mean((B[j]>.5)==ty)) for j,name in enumerate(names)]
    result=[]
    for w in (.25,.5,.75):
        M=mix(A,B,w)
        for j,name in enumerate(names):
            p=M[j];bl,nl=losses(p)
            result.append(dict(name=name,weight=w,ba=mean((p>.5)==ty),absoluteLower=lower(((p>.5)==ty).astype(int)),brier=mean(bl),logloss=mean(nl),vsExpand=comp(p,A[j]),vsRoll=comp(p,B[j]),vsLAST=comp(p,M[0]),vsCOUNT=comp(p,M[1]),vsLag=comp(p,M[j+1 if j%2==0 else j-1]) if j>=2 else None,properExpand=proper(p,A[j]),properRoll=proper(p,B[j]),properLAST=proper(p,M[0]),properCOUNT=proper(p,M[1])))
    out.append(dict(n=n,window=k,parent=parent,result=result))
print(json.dumps(dict(prefix=prefix,train=len(y),cal=len(cy),depthFixture=m.depth_fixture(),windows=out),sort_keys=True,indent=2))
