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
    a=np.count_nonzero(x==0,axis=1);b=np.count_nonzero(x==2,axis=1)
    G=np.zeros(len(t),bool)
    for k in np.flatnonzero(ok):G[k]=bool(parse(x[k])[0])
    votes=np.where(ok,np.sign(b-a),0)
    return G,votes,9*a+b,ok
def main(ref,*files):
    import pandas as pd
    t,y,prior,p=load(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","cut")
    use=t>=B(2017)
    t,y,prior,p=[a[use] for a in (t,y,prior,p)]
    packs=[]
    pins=[
        "4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",
        "5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",
        "0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",
        "cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",
        "3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"]
    assert len(files)==5 and (t%3600==0).all()
    for pn,year,sha in zip(files,range(2017,2022),pins):
        assert hashlib.sha256(Path(pn).read_bytes()).hexdigest()==sha
        frame=pd.read_csv(pn,usecols=['datetime_utc','close'])
        m=pd.to_datetime(frame.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
        assert m[0]>=B(year) and m[-1]<B(year+1)
        packs.append((m+60,frame.close.to_numpy()))
    minutes,close=(np.concatenate(s) for s in zip(*packs))
    assert np.all(np.diff(minutes)>0) and np.isfinite(close).all()
    g,v,key,ok=features(t,minutes,close)
    A=(t>=B(2020))&(t<B(2021))&ok
    freq=np.array([np.mean(g[A&(key==k)]) if np.any(A&(key==k)) else 0 for k in range(81)])
    matched=np.random.default_rng(216).random(len(t))<freq[key]
    base=p>prior
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    feature=((v*g),(v),(v*matched))
    names=("cycle_gate","ungated_histogram","matched_histogram")
    out={}
    for name,M in [("2017_19",t<B(2020)),*((str(k),(t>=B(k))&(t<B(k+1))) for k in (2017,2018,2019,2021))]:
        ym=y[M];bm=base[M];n=len(ym)
        rng=np.random.default_rng(911);b=24
        z=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
        w=ym[z];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
        out[name]=dict(n=n,active_grid=int(ok[M].sum()),base=score(ym,bm),arms={})
        for label,e in zip(names,feature):
            q=(p-.02*e>prior)[M]
            delta=q[z].astype(int)-bm[z].astype(int)
            dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
            out[name]["arms"][label]=dict(score=score(ym,q),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),
                active=int(np.count_nonzero(e[M])),CI=np.quantile(dd,[.05,.95]).tolist())
    assert out["2021"]["arms"]["cycle_gate"]["repairs"]==88
    assert out["2021"]["arms"]["cycle_gate"]["new_errors"]==67
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
