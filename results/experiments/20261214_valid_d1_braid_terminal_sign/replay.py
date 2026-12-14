import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

def quotient(w):
    old=0; blocks=[]
    for i,x in enumerate(w,1):
        if not x:continue
        if x!=old:blocks.append(1);old=x
        else:blocks[-1]=2
        n=len(blocks)
        if n>=6 or n==5 and max(blocks[1],blocks[3])==2 or n==4 and min(blocks[1],blocks[2])==2:
            return i,n
    return 0,len(blocks)


def feat(a, delta=10800):
    if len(a)!=9 or any(col[0]!=a[0][0]+delta*i for i,col in enumerate(a)):return None
    p=[col[1] for col in a]
    w=tuple(int(x>q)-int(x<q) for x,q in zip(p[1:],p))
    x=quotient(w)[0]
    A=(1,-1,1);B=(-1,1,-1);i=j=up=dn=share=count=0
    for k,s in enumerate(w,1):
        if i<3 and s==A[i]:i+=1
        if j<3 and s==B[j]:j+=1
        if i==j==3 and not share:share=k
        up+=s==1;dn+=s==-1
        if min(up,dn)>=3 and not count:count=k
    assert not x or max(share,count)<=x
    sign=int(p[-1]>p[0])-int(p[-1]<p[0])
    return ((x,share,count),(sign*(9-x)/8 if x else 0,sign,sign if x else 0))

def grid_stamp(p, year):
    verify(p,{2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}[year])
    T={};a=[];prev=B(year)-60
    with gzip.open(p,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(year)<=t<B(year+1) and t%60==0 and t>prev;prev=t
            if t%3600==0:a=[]
            a.append((t,r["close"]))
            if t%3600==3540 and len(a)==60 and a[0][0]==t-3540:T[t+60]=Decimal(a[-1][1])
    return T
verify=check
def main(y20,y21,ref):
    f=[(i*60,x) for i,x in enumerate((5,6,5,6,5,6,5,5,6))]
    assert feat(f,60)[0]==(6,4,6) and feat(f[:-2]+f[-1:],60) is None
    check(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    X=grid_stamp(y20,2020)|grid_stamp(y21,2021)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(set(t))==len(t)==731 and (t%86400==0).all()
    anchor=[]
    for o in t-86400:
        u=[int(o)-10800*j for j in range(8,-1,-1)]
        if all(x in X for x in u):anchor.append(feat([(x,X[x]) for x in u]))
        else:anchor.append(((0,0,0),(np.nan,)*3))
    F=np.array([a[1] for a in anchor]); C=np.array([a[0] for a in anchor])
    mask=np.isfinite(F).all(axis=1);train=(t<B(2021))&mask; test=(t>=B(2021));active=mask[test]
    assert test.sum()==365 and train.sum()>300
    xt=F[train]; mu=xt.mean(axis=0); std=xt.std(axis=0); assert (std>0).all()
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
    differ=(C[test,0]!=C[test,2])&active
    errs=[int(np.sum(differ&err&(y==k))) for k in (0,1)]
    out=dict(closures=[int(v) for v in (C[test]>0).sum(axis=0)],changed_vs_quota=int(differ.sum()),reachable_errors=errs,train=int(train.sum()),eligible=int(active.sum()),test=int(n),baseline=score(p,np.ones(n,dtype=bool)),baseline_eligible=score(p,active),arms={})
    out["oracle"]=out["baseline"][0]+sum(errs/(2*den))
    V={}
    for j,key in enumerate(("braid","terminal","terminal_gate")):
        v=p.copy(); v[active]=np.clip(v[active]+(F[test][active,j]-mu[j])*beta[j]/std[j],0,1)
        ep=(v>prior[test])!=y
        V[key]=ep
        signed=err.astype(int)-ep.astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        deltas=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["arms"][key]=dict(full=score(v,np.ones(n,dtype=bool)),eligible=score(v,active),repair=int((err&~ep).sum()),damage=int((~err&ep).sum()),diff_ci=[float(f) for f in np.quantile(deltas,[.025,.975])])
    assert out["arms"]["braid"]["repair"]==34 and out["arms"]["braid"]["damage"]==27 and abs(out["arms"]["braid"]["full"][0]-.5747461395181157)<1e-14
    out["paired_against_witness"]={}
    for key in ("terminal","terminal_gate"):
        signed=V[key].astype(int)-V["braid"].astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        vals=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["paired_against_witness"][key]=dict(delta=float(np.mean(daily.sum(axis=0)/den)),CI=list(map(float,np.quantile(vals,[.025,.975]))),useful=int((signed>0).sum()),harmful=int((signed<0).sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
