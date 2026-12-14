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
def hit(w):
    for i,x in enumerate(accumulate(w),1):
        if abs(x)>=2:return i,1 if x>0 else -1
    return (0,0)
def sg(x):return (x>0)-(x<0)
def order(a,b,d=2):return -1 if a+d<b else 1 if b+d<a else 0
SPOT=("4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e","5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c","cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
BIN=("0ebedd17183039d66b8a11bd85b0726b9cd7e0072a02f1ce69152ba6e98d7871","930aa36136ca5f814fcd16765feb637d6e56f16c080f32291a207d0ae66b6572","6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7","07ff8e3aa21d340a9e25c32644a4cd6c15e4280879d39815159eb5c858895488","cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2")
def grid(times,px,q):
    idx=np.minimum(np.searchsorted(times,q),len(times)-1)
    ok=np.all(times[idx]==q,axis=1)
    X=np.sign(np.diff(px[idx],axis=1)).astype(int)
    return X,ok
def encode(X,Y,ok):
    K=np.zeros((len(X),5),dtype=int)
    for i in np.flatnonzero(ok):
        a,b=hit(X[i]),hit(Y[i])
        if not (a[0] and b[0]):continue
        K[i,4]=int(a[1]!=b[1])+1
        z=order(a[0],b[0]);w=sg(a[0]-b[0])
        if z:
            p,q=(a,b) if z<0 else (b,a)
            K[i,0]=p[1];K[i,1]=q[1]
        if w:K[i,2]=(a if w<0 else b)[1]
        K[i,3]=int((a[1]+b[1])/2)
    return K
def main(ref,p0,p1):
    import pandas as pd
    t,y,prior,p=load(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","cut")
    TT=[];YY=[];PP=[];PR=[];FF=[];OK=[]
    for year,sha1,sha2 in zip(range(2017,2022),SPOT,BIN):
        src=Path(p0)/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
        bs=Path(p1)/f"BTCUSDT-1m-{year}-11.zip"
        assert hashlib.sha256(src.read_bytes()).hexdigest()==sha1
        assert hashlib.sha256(bs.read_bytes()).hexdigest()==sha2
        origin=t-3600
        nov=int(datetime(year,11,1,tzinfo=timezone.utc).timestamp())
        dec=int(datetime(year,12,1,tzinfo=timezone.utc).timestamp())
        use=(origin>=nov)&(origin<dec)
        s=pd.read_csv(src,usecols=["datetime_utc","close"])
        st=pd.to_datetime(s.datetime_utc,utc=True).astype('int64').to_numpy()//10**9+60
        b=pd.read_csv(bs,header=None,usecols=[0,4,6])
        op=b[0].to_numpy(dtype=np.int64);ct=b[6].to_numpy(dtype=np.int64)+1
        good=(ct-op==60000)&(ct%60000==0)
        bt=ct[good]//1000
        assert np.all(np.diff(st)>0) and np.all(np.diff(bt)>0)
        q=origin[use,None]-120-np.arange(6,-1,-1)*60
        X,x=grid(st,s.close.to_numpy(),q);Y,z=grid(bt,b[4].to_numpy()[good],q)
        ok=x&z; F=encode(X,Y,ok)
        for k in (6,len(F)//2,len(F)-1):
            a=st<=origin[use][k]-120;c=bt<=origin[use][k]-120
            x0,x1=grid(st[a],s.close.to_numpy()[a],q[:k+1])
            z0,z1=grid(bt[c],b[4].to_numpy()[good][c],q[:k+1])
            assert np.array_equal(encode(x0,z0,x1&z1),F[:k+1])
        for L,V in ((TT,t),(YY,y),(PP,p),(PR,prior)):L.append(V[use])
        FF.append(F);OK.append(ok)
    t,y,p,prior,F,ok=map(np.concatenate,(TT,YY,PP,PR,FF,OK))
    M=t>=B(2021);A=~M;base=p>prior
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym);assert n==720
    rng=np.random.default_rng(911);b=24
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(ok[A].sum()),eligible_monitor=int(ok[M].sum()),
             both=int(np.count_nonzero(F[M,4])),both_disagree=int((F[M,4]==2).sum()),
             lead_vs_lag_distinct=int(((F[M,0]!=0)&(F[M,0]!=F[M,1])).sum()),baseline=score(ym,bm),arms={})
    for j,name in enumerate(("certified_lead","same_dates_laggard","nominal_lead","paired_sign_agreement")):
        e=F[:,j]
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
