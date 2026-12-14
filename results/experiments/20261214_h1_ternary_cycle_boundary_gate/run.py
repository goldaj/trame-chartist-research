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
from itertools import pairwise
def parse(w):
    f=0; first=0
    for k,(a,b) in enumerate(pairwise(w),2):
        f+=(0,1,-1)[(b-a)%3]
        if b==w[0]:
            assert f%3==0
            first=first or k
            if f:return k,int(f>0)*2-1,first
    return 0,0,first
def features(t,minutes,close):
    orig=t-3600
    q=orig[:,None]-np.arange(8,-1,-1)*60
    j=np.minimum(np.searchsorted(minutes,q),len(minutes)-1)
    ok=(minutes[j]==q).all(axis=1)
    z=close[j]; ret=10000*np.log(z[:,1:]/z[:,:-1])
    x=1+(ret>1).astype(int)-(ret< -1).astype(int)
    a=np.zeros((len(t),2),int);f=np.zeros(len(t),int);e=f.copy()
    for k in np.flatnonzero(ok):
        d,s,_=parse(x[k])
        a[k]=(d,s)
        if d:
            assert s==(0,1,-1)[(x[k,d-1]-x[k,d-2])%3]
            f[k]=x[k,-1]-1
            e[k]=np.sign(np.count_nonzero(x[k]==2)-np.count_nonzero(x[k]==0))
    return a,f,e,ok
def main(ref,p0,p1):
    import pandas as pd
    t,y,prior,p=load(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","cut")
    use=t>=B(2020)
    t,y,prior,p=[a[use] for a in (t,y,prior,p)]
    packs=[]
    for pn,year,sha in ((p0,2020,"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532"),
                       (p1,2021,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")):
        assert hashlib.sha256(Path(pn).read_bytes()).hexdigest()==sha
        frame=pd.read_csv(pn,usecols=['datetime_utc','close'])
        m=pd.to_datetime(frame.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
        assert m[0]>=B(year) and m[-1]<B(year+1)
        packs.append((m+60,frame.close.to_numpy()))
    minutes,close=(np.concatenate(s) for s in zip(*packs))
    assert np.all(np.diff(minutes)>0) and np.isfinite(close).all()
    g,f,e,ok=features(t,minutes,close)
    for k in (11,1999,len(t)-1):
        m=minutes<=t[k]-3600
        assert m.any()
        for a,b in zip(features(t[:k+1],minutes[m],close[m]),(g,f,e,ok)):
            assert np.array_equal(a,b[:k+1])
    base=p>prior
    M=t>=B(2021);A=~M
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym);assert n==8760
    rng=np.random.default_rng(911);b=24
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(ok[A].sum()),eligible_monitor=int(ok[M].sum()),
             unique_duration_counts=np.bincount(g[M,0],minlength=9).tolist(),baseline=score(ym,bm),arms={})
    for name,e in (("cycle",g[:,1]),("final_letter_same_gate",f),("histogram_same_gate",e)):
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
