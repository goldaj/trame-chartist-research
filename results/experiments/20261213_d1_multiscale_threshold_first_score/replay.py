from collections import Counter
import csv,gzip,hashlib,json,sys
from fractions import Fraction
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
import numpy as np
B=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
E=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
H=86400
def verify(f,d):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==d
def describe(a):
    op,lo,hi,cl,V=a[0][1],min(b[3] for b in a),max(b[2] for b in a),a[-1][4],sum(b[5] for b in a)
    if lo==hi or op==cl or V<=0:return None
    r=Fraction(cl-lo)/Fraction(hi-lo)
    assert 0<=r<=1
    return r,cl>op
def parse(x):
    L=[-1,-1]; U=[5,5]
    for j,p in enumerate(x,1):
        for i,(r,up) in enumerate(p):
            if up:U[i]=min(U[i],r)
            else:L[i]=max(L[i],r)
        if any(a>=b for a,b in zip(L,U)):return -j
        if max(L)>=min(U):return j
    return 0
def box(a):return tuple(tuple((min(3,int(4*r)),up) for r,up in p) for p in a)

def features(l,d,margin):
    p=l[-1]
    core=[float(p[0][0]),float(p[1][0]),int(p[0][1]),int(p[1][1]),int(margin>0),abs(margin)]
    witness=[]
    for i in range(d):
        for j in range(d):
            for side in (0,1):
                a,up=l[i][side]; b,q=l[j][1-side]
                if not up and q and a>=b:
                    witness.append((i,j,side,a-b))
    assert witness
    age=d-1-min(i for i,j,s,w in witness)
    gap=max(w for i,j,s,w in witness)
    side=next(s for i,j,s,w in witness if w==gap)
    delay=core+[d,age]
    exact=delay+[float(gap),side,int(parse(l[d-1:d])!=1)]
    return core,delay,exact

def read_day(path,B,E,pin):
    verify(path,pin)
    vals={}; day=None; acc=[];prev=-1
    with gzip.open(path,'rt') as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x['datetime_utc']).timestamp())
            assert B<=t<E and t%60==0 and t>prev
            prev=t; hour=t//H
            if hour!=day:acc=[];day=hour
            acc.append((t,*(Decimal(x[k]) for k in ("open","high","low","close","volume"))))
            if t%H==H-60 and len(acc)==1440 and acc[0][0]==t-(H-60):
                u,v=describe(acc),describe(acc[-360:])
                if u is not None and v is not None:vals[t+60]=(u,v)
    return vals

def main(folder,basepath):
    A=int(datetime(2020,1,1,tzinfo=timezone.utc).timestamp())
    maps=[read_day(Path(folder)/"BTCUSD_bitstamp_1min_2020.csv.gz",A,B,"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532"),
          read_day(Path(folder)/"BTCUSD_bitstamp_1min_2021.csv.gz",B,E,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")]
    verify(basepath,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    with np.load(basepath,allow_pickle=False) as g:
        sel=(g["t"]>=A)&(g["t"]<E)
        h,Y,p,q=(g[k][sel] for k in ("t","y","prior","additive"))
    Y=Y.astype(bool)
    logit=lambda x:np.log(x/(1-x))
    margin=logit(q)-logit(p)
    assert np.isfinite(margin).all()
    act=[]; eligible=[]; boxed=[]; xs=[[],[],[]]
    for i,t in enumerate(h):
        d=maps[int(t>=B)]
        l=[d.get(t-j*H) for j in (3,2,1)]
        if any(v is None for v in l):continue
        eligible.append(i)
        q0=parse(box(l))
        if q0>0:boxed.append(i)
        n=parse(l)
        if n>0:
            act.append(i)
            for x,v in zip(xs,features(l,n,margin[i])):x.append(v)
    idx=np.array(act); active_test=h[idx]>=B; train=~active_test;mon=h>=B
    assert np.all(h%H==0) and sum(h>=B)==365
    y=Y[mon]; C=(q>p)[mon]
    ba=lambda f:(float(f[y].mean())+float((~f[~y]).mean()))/2
    week=h[mon].astype('datetime64[s]').astype('datetime64[M]')
    g=np.unique(week,return_inverse=True)[1]
    samp=np.random.default_rng(17).integers(0,g.max()+1,size=(999,g.max()+1))
    wt=.5/np.bincount(y.astype(int))[y.astype(int)]
    bad=np.flatnonzero(mon)[~(C==y)]
    full=np.flatnonzero(mon)
    out=dict(ba_twin=ba(C),n=int(mon.sum()),common_2021=int(sum(mon[eligible])),train_n=int(train.sum()),active_n=int(active_test.sum()),box_active=int(sum(mon[boxed])),arms={})
    for name,l in (("boxed",boxed),("exact",idx)):
        qx=np.isin(full,np.intersect1d(l,bad))
        out[name+"_errors"]=int(qx.sum());out[name+"_perfect_oracle"]=ba(C)+float(wt[qx].sum())
    if sum(train)<40:
        print(json.dumps(out,indent=2));return
    for k,X in zip(("levels","timing","fracture"),xs):
        X=np.array(X,float); sd=X[train].std(axis=0);ok=sd>0
        U=(X[:,ok]-X[train][:,ok].mean(axis=0))/sd[ok]
        W=U[train];z=margin[idx][train];a=Y[idx][train];beta=np.zeros(W.shape[1])
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+W@beta,-40,40)))
            beta-=np.linalg.solve((W.T*(fit*(1-fit)))@W+20*np.eye(len(beta)),W.T@(fit-a)+20*beta)
        adj=U[active_test]@beta
        t=idx[active_test];fp=(q>p).copy();fp[t]=np.where(adj==0,fp[t],margin[t]+adj>0);f=fp[mon]
        eq=f==y; bc=C==y;repair=eq&~bc;harm=~eq&bc
        diff=repair.astype(int)-harm.astype(int)
        W0=np.stack([np.bincount(g,weights=v,minlength=g.max()+1) for v in (diff*~y,diff*y,~y,y)],axis=1)
        V=W0[samp].sum(axis=1)
        ci=np.quantile((V[:,0]/V[:,2]+V[:,1]/V[:,3])/2,[.025,.975])
        out["arms"][k]=dict(ba=ba(f),repair=int(repair.sum()),harm=int(harm.sum()),ci95=ci.tolist())
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
