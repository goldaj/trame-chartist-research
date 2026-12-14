import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

from functools import reduce
from operator import or_
def emit(a,x):return abs(a-x) if a else 0
def binary(w):
    cost=[emit(w[0],x)//2 for x in (-1,1)]
    start=[1,4]
    yield tuple(cost),tuple(start)
    for a in w[1:]:
        c=[];s=[]
        for i,x in enumerate((-1,1)):
            q=[v+2*(j!=i)+emit(a,x)//2 for j,v in enumerate(cost)]
            z=min(q);c.append(z);s.append(reduce(or_,(start[j] for j,v in enumerate(q) if v==z),0))
        cost,start=c,s
        yield tuple(c),tuple(s)



def tokens(w):
    a=first=bar=0;m=0
    for i,(_,b) in enumerate(binary(w),1):
        a=b[0]|b[1]
        if a in (1,4):
            a=i if a==4 else -i
            break
    else:a=0
    for i,k in enumerate(w,1):
        if not first and k:first=i*k
        m+=k
        if not bar and abs(m)>=3:bar=(i+1)*(1 if m>0 else -1)
    if abs(bar)>len(w):bar=0
    return a,first,bar

def feat(a):
    if len(a)!=9 or any(col[0]!=a[0][0]+60*i for i,col in enumerate(a)):return None
    p=[col[1] for col in a]
    w=tuple(int(x>q)-int(x<q) for x,q in zip(p[1:],p))
    c=tokens(w)
    return c,tuple(np.sign(k)*(9-abs(k))/8 if k else 0 for k in c)

def series(path,y):
    check(path,PIN[y]); prev=B(y)-60; day=[]; M={}
    with gzip.open(path,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t%60==0 and t>prev;prev=t
            if t%3600==3060:day=[]
            if t%3600<3060:continue
            day.append((t,Decimal(r["close"])))
            if t%3600==3540:
                x=feat(day)
                if x is not None:M[t+60]=x
    return M

def main(y20,y21,ref):
    assert tokens((-1,-1,-1,-1))==(-4,-1,-4) and tokens((0,0,0,0))==(0,0,0)
    assert feat([(0,Decimal(10))]) is None
    check(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    X=series(y20,2020)|series(y21,2021)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","cut"))
    anchor=[X.get(int(o),((0,0,0),(np.nan,)*3)) for o in t-3600]
    F=np.array([a[1] for a in anchor]); C=np.array([a[0] for a in anchor])
    mask=np.isfinite(F).all(axis=1);train=(t<B(2021))&mask; test=(t>=B(2021));active=mask[test]
    assert test.sum()==8760 and train.sum()>8000
    xt=F[train]; mu=np.zeros(3); std=np.sqrt((xt**2).mean(axis=0)); assert (std>0).all()
    z=(xt-mu)/std;beta=(z.T@(y[train]-p[train])/len(xt))/(1.1)
    n=test.sum(); y=y[test].astype(bool); p=p[test]; base=p>prior[test]; err=base!=y
    den=np.array([(~y).sum(),y.sum()])
    d=(t[test]-B(2021))//86400
    days=np.unique(d,return_inverse=True)[1]
    assert len(set(days))==365
    day_d=np.stack([np.bincount(days,weights=y==k) for k in range(2)],axis=1)
    rng=np.random.default_rng(20261214); idx=rng.integers(0,365,size=(2000,365)); sm=day_d[idx].sum(axis=1)
    def score(p,sel):
        dc=p>prior[test]
        return [float((np.mean(dc[sel&y])+np.mean(~dc[sel&~y]))/2),float(np.mean((p[sel]-y[sel])**2))]
    differ=(C[test,0]!=C[test,2])&active
    errs=[int(np.sum(differ&err&(y==k))) for k in (0,1)]
    out=dict(closures=[int(v) for v in (C[test]!=0).sum(axis=0)],changed_vs_barrier=int(differ.sum()),exclusive_consensus=int(((C[test,0]!=0)&(C[test,2]==0)&active).sum()),exclusive_barrier=int(((C[test,0]==0)&(C[test,2]!=0)&active).sum()),reachable_errors=errs,train=int(train.sum()),eligible=int(active.sum()),test=int(n),baseline=score(p,np.ones(n,dtype=bool)),baseline_eligible=score(p,active),arms={})
    out["oracle"]=out["baseline"][0]+sum(errs/(2*den))
    P={}
    for j,key in enumerate(("consensus","first_sign","barrier_delay")):
        v=p.copy(); v[active]=np.clip(v[active]+(F[test][active,j]-mu[j])*beta[j]/std[j],0,1)
        assert np.array_equal(v[C[test,j]==0],p[C[test,j]==0])
        P[key]=v
        ep=(v>prior[test])!=y
        signed=err.astype(int)-ep.astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        deltas=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["arms"][key]=dict(full=score(v,np.ones(n,dtype=bool)),eligible=score(v,active),repair=int((err&~ep).sum()),damage=int((~err&ep).sum()),diff_ci=[float(f) for f in np.quantile(deltas,[.025,.975])])
    assert differ.sum()==103 and np.all(C[test][differ,0]==0)
    a=P["barrier_delay"];b=P["consensus"];mask_fixed=np.where(differ,p,a)
    assert np.array_equal(mask_fixed[~differ],a[~differ])
    out["attribution"]={}
    e0=err
    for name,q,q0 in (("fixed_mask_vs_CUT",mask_fixed,p),("mask_only",mask_fixed,a),("refit_after_mask",b,mask_fixed)):
        e=(q>prior[test])!=y
        e0=(q0>prior[test])!=y
        out["attribution"][name]=dict(score=score(q,np.ones(n,dtype=bool)),ref=score(q0,np.ones(n,dtype=bool)),
           repair=int((e0&~e).sum()),damage=int((~e0&e).sum()),number_probabilities_different=int((q!=q0).sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
