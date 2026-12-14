import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

def race(sign,v,budget):
    u=[0,0]
    for i,(z,x) in enumerate(zip(sign,v),1):
        if z:
            k=int(z>0);u[k]+=x
            if u[k]>=budget:return z*i
    return 0
def feat(a):
    if len(a)!=24 or any(col[0]!=a[0][0]+3600*i for i,col in enumerate(a)):return None
    p=[col[1] for col in a];v=[col[2] for col in a]
    if not all(x.is_finite() and x>=0 for x in v):return None
    b=sum(v[:12])/2
    if b<=0:return None
    q=tuple(int(x>o)-int(x<o) for x,o in zip(p[12:],p[11:-1]));r=v[12:]
    C=(race(q,r,b),race(q,[1]*12,6),race(q,r[-5:]+r[:-5],b))
    k=abs(C[1])
    if not k:return (0,0,0),(0.,0.,0.)
    z=q[:k];s=r[:k];j=5%k
    def sign(v):
        a=sum(x*u for x,u in zip(z,v))
        return int(a>0)-int(a<0)
    votes=(int(C[1]>0)-int(C[1]<0),sign(s),sign(s[-j:]+s[:-j]) if j else sign(s))
    return tuple(x*k for x in votes),tuple(x*(13-k)/12 for x in votes)

def series(path,y):
    check(path,PIN[y]); prev=B(y)-60; day=[]; M={}
    with gzip.open(path,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t%60==0 and t>prev;prev=t
            if t%3600==0:day=[]
            day.append((t,Decimal(r["close"]),Decimal(r["volume"])))
            if t%3600==3540:
                if len(day)==60 and day[0][0]==t-3540 and all(v.is_finite() and v>=0 for _,_,v in day):
                    M[t+60]=(t+60,day[-1][1],sum(v for _,_,v in day))
    return M

def main(y20,y21,ref):
    assert race((0,1,-1),(10,2,4),2)==2 and race((0,-1,1),(10,1,1),2)==0
    assert feat([(0,Decimal(10),Decimal(1))]) is None
    fixture=[(i*3600,Decimal(i+1),Decimal(1)) for i in range(24)]
    other=fixture[:18]+[(i*3600,Decimal(1000-i),Decimal(i)) for i in range(18,24)]
    assert feat(fixture)==feat(other) and feat(fixture)[0]==(6,6,6)
    check(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    X=series(y20,2020)|series(y21,2021)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(set(t))==len(t)==731 and (t%86400==0).all()
    anchor=[]
    for o in t-86400:
        u=[int(o)-3600*j for j in range(23,-1,-1)]
        x=feat([X[t] for t in u]) if all(x in X for x in u) else None
        anchor.append(x if x is not None else ((0,0,0),(np.nan,)*3))
    F=np.array([a[1] for a in anchor]); C=np.array([a[0] for a in anchor])
    mask=np.isfinite(F).all(axis=1);train=(t<B(2021))&mask; test=(t>=B(2021));active=mask[test]
    assert test.sum()==365 and train.sum()>300
    xt=F[train]; mu=np.zeros(3); std=np.sqrt((xt**2).mean(axis=0)); assert (std>0).all()
    z=(xt-mu)/std;beta=(z.T@(y[train]-p[train])/len(xt))/(1.1)
    n=test.sum(); y=y[test].astype(bool); p=p[test]; base=p>prior[test]; err=base!=y
    den=np.array([(~y).sum(),y.sum()])
    d=np.array([datetime.fromtimestamp(int(x),timezone.utc).month-1 for x in t[test]])
    days=np.unique(d,return_inverse=True)[1]
    assert len(set(days))==12
    day_d=np.stack([np.bincount(days,weights=y==k) for k in range(2)],axis=1)
    rng=np.random.default_rng(20261214); idx=rng.integers(0,12,size=(2000,12)); sm=day_d[idx].sum(axis=1)
    def score(p,sel):
        dc=p>prior[test]
        return [float((np.mean(dc[sel&y])+np.mean(~dc[sel&~y]))/2),float(np.mean((p[sel]-y[sel])**2))]
    differ=(C[test,0]!=C[test,1])&active
    errs=[int(np.sum(differ&err&(y==k))) for k in (0,1)]
    out=dict(closures=[int(v) for v in (C[test]!=0).sum(axis=0)],changed_vs_count=int(differ.sum()),sides_oppose=int(((C[test,0]*C[test,1]<0)&active).sum()),exclusive_budget=int(((C[test,0]!=0)&(C[test,1]==0)&active).sum()),exclusive_count=int(((C[test,0]==0)&(C[test,1]!=0)&active).sum()),reachable_errors=errs,train=int(train.sum()),eligible=int(active.sum()),test=int(n),baseline=score(p,np.ones(n,dtype=bool)),baseline_eligible=score(p,active),arms={})
    out["oracle"]=out["baseline"][0]+sum(errs/(2*den))
    P={}
    for j,key in enumerate(("count","volume","rotated_volume")):
        v=p.copy(); v[active]=np.clip(v[active]+(F[test][active,j]-mu[j])*beta[j]/std[j],0,1)
        assert np.array_equal(v[C[test,j]==0],p[C[test,j]==0])
        P[key]=v
        ep=(v>prior[test])!=y
        signed=err.astype(int)-ep.astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        deltas=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["arms"][key]=dict(full=score(v,np.ones(n,dtype=bool)),eligible=score(v,active),repair=int((err&~ep).sum()),damage=int((~err&ep).sum()),diff_ci=[float(f) for f in np.quantile(deltas,[.025,.975])])
    assert out["closures"][0]==365
    out["attribution"]={}
    e=(P["volume"]>prior[test])!=y
    for target in ("count","rotated_volume"):
        e0=(P[target]>prior[test])!=y
        signed=e0.astype(int)-e.astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        vals=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["attribution"][target]=dict(delta=float(np.mean(daily.sum(axis=0)/den)),CI=list(map(float,np.quantile(vals,[.025,.975]))),useful=int((signed>0).sum()),harmful=int((signed<0).sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
