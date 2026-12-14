from itertools import accumulate
import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def load(ref,sha,key):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()==sha
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p=(g[z] for z in ("t","y","prior",key))
    assert np.all(np.diff(t)>0) and t[-1]<B(2022)
    return t,y.astype(bool),prior,p
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def cost(w,p):return len(w)-sum(max(Counter(w[j::p]).values(),default=0) for j in range(p))
def frozen(w,p):
    return [max(w[j:6:p],key=Counter(w[j:6:p]).get) for j in range(p)]
def close(w):
    a=cost(w[:6],2);b=cost(w[:6],3)
    if a!=b:return (0,0,a,b)
    for k in range(7,len(w)+1):
        m,n=cost(w[:k],2),cost(w[:k],3)
        assert m-a in (0,1) and n-b in (0,1)
        if m!=n:return (k,2 if m<n else 3,m,n)
        a,b=m,n
    return (0,0,a,b)
def features(t,minutes,closepx):
    orig=t-86400
    q=orig[:,None]-np.arange(10,-1,-1)*8640
    j=np.minimum(np.searchsorted(minutes,q),len(minutes)-1)
    ok=(minutes[j]==q).all(axis=1)
    z=closepx[j]; ret=10000*np.log(z[:,1:]/z[:,:-1])
    x=1+(ret>12).astype(int)-(ret< -12).astype(int)
    a=np.zeros((len(t),2),int);f=np.zeros(len(t),int);e=f.copy()
    for k in np.flatnonzero(ok):
        w=tuple(int(i) for i in x[k])
        d,p,_,_=close(w)
        if not d:continue
        T={p:frozen(w,p) for p in (2,3)}
        m,n=[sum(v!=T[r][i%r] for i,v in enumerate(w[6:d],6)) for r in (2,3)]
        a[k]=(d,T[p][10%p]-1)
        if m!=n:
            r=2 if m<n else 3
            f[k]=T[r][10%r]-1
        e[k]=T[3][10%3]-1
    return a,f,e,ok
def main(ref,*files):
    import pandas as pd
    t,y,prior,p=load(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")
    use=t>=B(2017)
    t,y,prior,p=[a[use] for a in (t,y,prior,p)]
    packs=[]
    pins=[
        "4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",
        "5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",
        "0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",
        "cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",
        "3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"]
    assert len(files)==5 and (t%86400==0).all()
    for pn,year,sha in zip(files,range(2017,2022),pins):
        assert hashlib.sha256(Path(pn).read_bytes()).hexdigest()==sha
        frame=pd.read_csv(pn,usecols=['datetime_utc','close'])
        m=pd.to_datetime(frame.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
        assert m[0]>=B(year) and m[-1]<B(year+1)
        packs.append((m+60,frame.close.to_numpy()))
    minutes,close=(np.concatenate(s) for s in zip(*packs))
    assert np.all(np.diff(minutes)>0) and np.isfinite(close).all()
    g,f,e,ok=features(t,minutes,close)
    for k in (4,600,len(t)-1):
        m=minutes<=t[k]-86400
        assert m.any()
        for a,b in zip(features(t[:k+1],minutes[m],close[m]),(g,f,e,ok)):
            assert np.array_equal(a,b[:k+1])
    base=p>prior
    M=t>=B(2021);A=~M
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym);assert n==365
    rng=np.random.default_rng(911);b=7
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(ok[A].sum()),eligible_monitor=int(ok[M].sum()),
             unique_duration_counts=np.bincount(g[M,0],minlength=11).tolist(),baseline=score(ym,bm),arms={})
    for name,e in (("refit_period",g[:,1]),("frozen_fit_period",f),("always_period_3_on_gate",e)):
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
