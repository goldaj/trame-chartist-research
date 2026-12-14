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
def alive(w,fifo):
    u=[]
    states=[]
    for i,z in enumerate(w,1):
        if z:
            if u and u[0][1]!=z:u.pop(0 if fifo else -1)
            else:u.append((i,z))
        states.append(tuple(u))
    return states

def features(t,minutes,close):
    orig=t-86400
    q=orig[:,None]-np.arange(8,-1,-1)*10800
    j=np.minimum(np.searchsorted(minutes,q),len(minutes)-1)
    ok=(minutes[j]==q).all(axis=1)
    x=np.sign(np.diff(close[j],axis=1)).astype(int)
    a=np.zeros(len(t),int);b=a.copy()
    for k in np.flatnonzero(ok):
        f,l=alive(x[k],True)[-1],alive(x[k],False)[-1]
        a[k]=sum(x[k])
        assert len(f)==len(l)==abs(a[k])
        assert sum(z for _,z in f)==sum(z for _,z in l)==a[k]
        b[k]=np.sign(a[k]) if sum(i-j for (i,_),(j,_) in zip(f,l))>0 else 0
    return a,b,ok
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
    net,g,ok=features(t,minutes,close)
    for k in (4,600,len(t)-1):
        m=minutes<=t[k]-86400
        assert m.any()
        for a,b in zip(features(t[:k+1],minutes[m],close[m]),(net,g,ok)):
            assert np.array_equal(a,b[:k+1])
    base=p>prior
    M=t>=B(2021);A=~M
    mag=np.abs(net)
    freq=np.array([np.mean(g[A&(mag==m)]!=0) if np.any(A&(mag==m)) else 0. for m in range(9)])
    control=np.where(np.random.default_rng(143).random(len(t))<freq[mag],np.sign(net),0)
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym);assert n==365
    rng=np.random.default_rng(911);b=7
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(ok[A].sum()),eligible_monitor=int(ok[M].sum()),
             train_activation_by_net_magnitude=freq.tolist(),baseline=score(ym,bm),arms={})
    for name,e in (("age_gap",g),("all_nonzero_net",np.sign(net)),("magnitude_matched",control)):
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
