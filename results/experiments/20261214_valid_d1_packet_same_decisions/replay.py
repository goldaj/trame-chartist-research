import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

from collections import Counter

def scan(w):
    S={((),0)}; clocks=[0,0,0];K=Counter()
    for i,x in enumerate(w,1):
        if x==0:continue
        U=set()
        for a,b in S:
            U.add((a+(x,),b))
            if a and a[-1]==-x: U.add((a[:-1],b))
            if b==0 and len(a)>=2 and a[-2]==-x:U.add((a[:-2]+a[-1:],1))
        S=U;K[x]+=1
        for j in (0,1):
            if not clocks[j] and any(not a and b<=j for a,b in S):clocks[j]=i
        if not clocks[2] and all(K[z]==K[-z] for z in (1,2)):clocks[2]=i
        assert ((),0) not in S or (K[1]==K[-1] and K[2]==K[-2])
        assert ((),1) not in S or (K[1]==K[-1] and K[2]==K[-2])
    return clocks



def feat(a, delta=10800):
    if len(a)!=9 or any(col[0]!=a[0][0]+delta*i for i,col in enumerate(a)):return None
    p=[col[1] for col in a]
    R=tuple(float(10000*(x-q)/q) for x,q in zip(p[1:],p))
    sign=int(p[-1]>p[0])-int(p[-1]<p[0])
    return R,sign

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
    assert scan((1,2,-1,-2))==[0,4,4] and scan((0,1,-1,0))==[3,3,3]
    assert feat([(0,Decimal(1))]) is None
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
        else:anchor.append(((np.nan,)*8,0))
    A=np.array([a[0] for a in anchor]); sign=np.array([a[1] for a in anchor])
    mask=np.isfinite(A).all(axis=1);train=(t<B(2021))&mask; test=(t>=B(2021));active=mask[test]
    tmp=np.abs(A[train].ravel()); threshold=np.median(tmp[tmp>0])
    M=np.sign(np.nan_to_num(A,nan=0)).astype(int)*(1+(np.abs(A)>threshold).astype(int))
    C=np.array([scan(tuple(m)) if present else [0]*3 for m,present in zip(M,mask)])
    F=np.where(C>0,sign[:,None]*(9-C)/8,0.)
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
    out=dict(closures=[int(v) for v in (C[test]>0).sum(axis=0)],changed_vs_strict=int(differ.sum()),new_closures=int(((C[test,0]==0)&(C[test,1]>0)&active).sum()),earlier=int(((C[test,0]>C[test,1])&(C[test,1]>0)&active).sum()),reachable_errors=errs,train=int(train.sum()),eligible=int(active.sum()),test=int(n),baseline=score(p,np.ones(n,dtype=bool)),baseline_eligible=score(p,active),arms={})
    out["oracle"]=out["baseline"][0]+sum(errs/(2*den))
    P={}
    for j,key in enumerate(("stack","one_pass","inventory")):
        v=p.copy(); v[active]=np.clip(v[active]+(F[test][active,j]-mu[j])*beta[j]/std[j],0,1)
        assert np.array_equal(v[C[test,j]==0],p[C[test,j]==0])
        P[key]=v
        ep=(v>prior[test])!=y
        signed=err.astype(int)-ep.astype(int)
        daily=np.stack([np.bincount(days,weights=signed*(y==k)) for k in range(2)],axis=1)
        deltas=(daily[idx].sum(axis=1)/sm).mean(axis=1)
        out["arms"][key]=dict(full=score(v,np.ones(n,dtype=bool)),eligible=score(v,active),repair=int((err&~ep).sum()),damage=int((~err&ep).sum()),diff_ci=[float(f) for f in np.quantile(deltas,[.025,.975])])
    for k in ("one_pass","inventory"):
        assert out["arms"][k]["repair"]==24 and out["arms"][k]["damage"]==20
    a,b=P["one_pass"],P["inventory"]; A,Bd=a>prior[test],b>prior[test]
    delta=(a-y)**2-(b-y)**2
    change=C[test,1]!=C[test,2]
    base_p=F[test][:,2]; common=F[test][:,1]
    out["attribution"]=dict(
        decision_difference=int((A!=Bd).sum()),
        origin_changes=int(change.sum()),
        same_frontier_probability_changes=int((~change&(a!=b)).sum()),
        different_frontier_probability_changes=int((change&(a!=b)).sum()),
        same_scalar=int((base_p==common).sum()),
        brier_delta_components=[float(delta[change].sum()/len(delta)),float(delta[~change].sum()/len(delta))]
    )
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
