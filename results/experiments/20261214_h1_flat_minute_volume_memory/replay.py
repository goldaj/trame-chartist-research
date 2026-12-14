import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

def feat(a,period=60):
    if len(a)!=period or any(t%60!=0 or t!=a[0][0]+60*i for i,(t,p,v) in enumerate(a)):return None
    s=0; signal=[]; volume=[]
    for (_,p,_),(_,q,v) in zip(a,a[1:]):
        if q!=p:s=(q>p)-(q<p)
        signal.append(s if p==q else 0);volume.append(v)
    u=np.array(volume);w=np.array(signal)
    if not np.all(np.isfinite(u)&(u>=0)) or u.sum()==0:return None
    return (u@w/u.sum(),w.mean(),np.roll(u,17)@w/u.sum())

def series(path,y):
    check(path,PIN[y]); prev=B(y)-60; day=[]; M={}
    with gzip.open(path,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t%60==0 and t>prev;prev=t
            if t%3600==0:day=[]
            day.append((t,Decimal(r["close"]),float(r["volume"])))
            if t%3600==3540:
                x=feat(day)
                if x is not None:M[t+60]=x
    return M

def main(y20,y21,ref):
    f=[(i*60,p,v) for i,(p,v) in enumerate([(10,9),(10,2),(11,1),(11,5),(9,2),(9,1)])]
    assert feat(f,6)[:2]==(4/11,0) and feat(f[:2]+f[3:],5) is None
    check(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    X=series(y20,2020)|series(y21,2021)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","cut"))
    F=np.array([X.get(int(o),(np.nan,)*3) for o in t-3600])
    mask=np.isfinite(F).all(axis=1);train=(t<B(2021))&mask; test=(t>=B(2021));active=mask[test]
    assert test.sum()==8760 and train.sum()>8000
    xt=F[train]; mu=xt.mean(axis=0); std=xt.std(axis=0); assert (std>0).all()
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
    out=dict(train=int(train.sum()),eligible=int(active.sum()),test=int(n),baseline=score(p,np.ones(n,dtype=bool)),baseline_eligible=score(p,active),arms={})
    for j,key in enumerate(("flat_volume","flat_count","rotated_volume")):
        v=p.copy(); v[active]=np.clip(v[active]+(F[test][active,j]-mu[j])*beta[j]/std[j],0,1)
        ep=(v>prior[test])!=y
        signed=err.astype(int)-ep.astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        deltas=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["arms"][key]=dict(full=score(v,np.ones(n,dtype=bool)),eligible=score(v,active),repair=int((err&~ep).sum()),damage=int((~err&ep).sum()),diff_ci=[float(f) for f in np.quantile(deltas,[.025,.975])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
