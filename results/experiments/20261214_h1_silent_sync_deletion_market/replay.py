import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

from itertools import product
from collections import Counter
import json

def move(x,a,i):
    if a==0:return x if i==1 else x+(x<2)-(x>2)
    return x if i==2 else max(0,min(4,x+a))

def next_end(q,a):return tuple(move(x,a,0) for x in q)
def clocks(w):
    nom=(0,4);others=set();N=W=S=0
    for i,a in enumerate(w,1):
        prev=nom;nom=next_end(nom,a)
        others={next_end(q,a) for q in others}|{prev}
        alive=others|{nom}
        if not N and nom[0]==nom[1]:N=i
        if not W and all(u==v for u,v in alive):W=i
        if not S and len(alive)==1 and nom[0]==nom[1]:S=i
    return N,N+1 if 0<N<len(w) else 0,W,S
def feat(a):
    if len(a)!=11 or any(col[0]!=a[0][0]+60*i for i,col in enumerate(a)):return None
    p=[col[1] for col in a]
    q=tuple(int(x>v)-int(x<v) for x,v in zip(p[1:],p))
    c=clocks(q)
    sign=int(p[-1]>p[0])-int(p[-1]<p[0])
    return c,tuple(sign*(11-k)/10 if k else 0 for k in c)

def series(path,y):
    check(path,PIN[y]); prev=B(y)-60; day=[]; M={}
    with gzip.open(path,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t%60==0 and t>prev;prev=t
            if t%3600==2940:day=[]
            if t%3600<2940:continue
            day.append((t,Decimal(r["close"])))
            if t%3600==3540:
                x=feat(day)
                if x is not None:M[t+60]=x
    return M

def main(y20,y21,ref):
    assert clocks((0,0,-1))==(2,3,0,0)
    assert clocks((0,0,0))==(2,3,3,3)
    assert feat([(0,Decimal(10))]) is None
    check(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    X=series(y20,2020)|series(y21,2021)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","cut"))
    anchor=[X.get(int(o),((0,)*4,(np.nan,)*4)) for o in t-3600]
    F=np.array([a[1] for a in anchor]); C=np.array([a[0] for a in anchor])
    mask=np.isfinite(F).all(axis=1);train=(t<B(2021))&mask; test=(t>=B(2021));active=mask[test]
    assert test.sum()==8760 and train.sum()>8000
    xt=F[train]; mu=np.zeros(4); std=np.sqrt((xt**2).mean(axis=0)); assert (std>0).all()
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
    differ=(C[test,1]!=C[test,3])&active
    errs=[int(np.sum(differ&err&(y==k))) for k in (0,1)]
    out=dict(closures=[int(v) for v in (C[test]>0).sum(axis=0)],changed_strong_vs_delay=int(differ.sum()),strong_later_or_absent=int(((C[test,1]>0)&((C[test,3]>C[test,1])|(C[test,3]==0))&active).sum()),strong_absent_despite_delay=int(((C[test,1]>0)&(C[test,3]==0)&active).sum()),reachable_errors=errs,train=int(train.sum()),eligible=int(active.sum()),test=int(n),baseline=score(p,np.ones(n,dtype=bool)),baseline_eligible=score(p,active),arms={})
    out["oracle"]=out["baseline"][0]+sum(errs/(2*den))
    for j,key in enumerate(("nominal","delay","weak","strong")):
        v=p.copy(); v[active]=np.clip(v[active]+(F[test][active,j]-mu[j])*beta[j]/std[j],0,1)
        assert np.array_equal(v[C[test,j]==0],p[C[test,j]==0])
        ep=(v>prior[test])!=y
        signed=err.astype(int)-ep.astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        deltas=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["arms"][key]=dict(full=score(v,np.ones(n,dtype=bool)),eligible=score(v,active),repair=int((err&~ep).sum()),damage=int((~err&ep).sum()),diff_ci=[float(f) for f in np.quantile(deltas,[.025,.975])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
