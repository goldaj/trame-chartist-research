import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"}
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
    return ((x,share,count),(sign*(9-x)/8 if x else 0,sign if x else 0,sign))

def grid_stamp(p, year):
    verify(p,PIN[year])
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
def main(a,b,c,ref):
    f=[(i*60,x) for i,x in enumerate((5,6,5,6,5,6,5,5,6))]
    assert feat(f,60)[0]==(6,4,6) and feat(f[:-2]+f[-1:],60) is None
    check(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    X=grid_stamp(a,2017)|grid_stamp(b,2018)|grid_stamp(c,2019)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2017))&(g["t"]<B(2020))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(set(t))==len(t)==1095 and (t%86400==0).all()
    anchor=[]
    for o in t-86400:
        u=[int(o)-10800*j for j in range(8,-1,-1)]
        if all(x in X for x in u):anchor.append(feat([(x,X[x]) for x in u]))
        else:anchor.append(((0,0,0),(np.nan,)*3))
    F=np.array([a[1] for a in anchor]); C=np.array([a[0] for a in anchor])
    mask=np.isfinite(F).all(axis=1); y=y.astype(bool); d0=p>prior
    pred={k:p.copy() for k in ("duration","masked_sign","terminal_sign")}
    steps={}
    def evaluate(use,tag):
        yt=y[use]; base=d0[use];err=base!=yt
        D=np.array([(datetime.fromtimestamp(int(x),timezone.utc).year,datetime.fromtimestamp(int(x),timezone.utc).month) for x in t[use]])
        _,days=np.unique(D,axis=0,return_inverse=True)
        n=len(set(days));rows=[]
        for cls in (0,1):rows.append(np.bincount(days,weights=yt==cls))
        day_d=np.stack(rows,axis=1)
        idx=np.random.default_rng(20261214).integers(0,n,size=(2000,n));den=day_d[idx].sum(axis=1)
        good=(den>0).all(axis=1)
        def pair(x):
            z=x>prior[use]
            return [float((z[yt].mean()+(~z[~yt]).mean())/2),float(np.mean((x-yt)**2))]
        out=dict(n=int(use.sum()),eligible=int((mask&use).sum()),closed=int((use&(C[:,0]>0)).sum()),TWIN=pair(p[use]),arms={})
        for name,vall in pred.items():
            v=vall[use];e=(v>prior[use])!=yt; signed=err.astype(int)-e.astype(int)
            daily=np.stack([np.bincount(days,weights=signed*(yt==k)) for k in (0,1)],axis=1)
            rng=(daily[idx].sum(axis=1)[good]/den[good]).mean(axis=1)
            if name!="terminal_sign":assert np.array_equal(v[C[use,0]==0],p[use][C[use,0]==0])
            out["arms"][name]=dict(score=pair(v),repair=int((err&~e).sum()),damage=int((~err&e).sum()),open_changes=int(((C[use,0]==0)&(err!=e)).sum()),diff_ci=[float(x) for x in np.quantile(rng,[.025,.975])],resamples=len(rng))
        return out
    for yr in (2018,2019):
        train=(t>=B(yr-1))&(t<B(yr))&mask
        dest=(t>=B(yr))&(t<B(yr+1));use=dest&mask
        assert train.sum()>300 and dest.sum()==365
        norm=np.sqrt((F[train]**2).mean(axis=0));assert np.min(norm)>0
        z=F[train]/norm;b=z.T@(y[train]-p[train])/len(z)/1.1
        for j,k in enumerate(pred):
            pred[k][use]=np.clip(p[use]+F[use,j]/norm[j]*b[j],0,1)
        steps[yr]=evaluate(dest,yr);steps[yr]["train"]=int(train.sum())
    steps["pooled"]=evaluate(t>=B(2018),"pooled")
    print(json.dumps(steps,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
