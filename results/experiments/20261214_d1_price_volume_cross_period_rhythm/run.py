import sys,json,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
def start(y):return int(pd.Timestamp(f"{y}-01-01",tz="UTC").timestamp())
def sha(path,expected): assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==expected
def norm(r):
    r=r-r.mean(axis=1,keepdims=True)
    s=np.abs(r).sum(axis=1,keepdims=True)
    return np.divide(r,s,out=np.zeros_like(r),where=s>0)
def area(r,v):
    x=norm(r);y=norm(v);a,b=np.triu_indices(4,1)
    return (x[:,a]*y[:,b]-y[:,a]*x[:,b]).sum(axis=1)
def votes(r,v):
    a=norm(r)@np.array([1.,-1.,1.,-1.])
    h=np.array([-1.,-1.,1.,1.])
    return {"actual":a*(norm(v)@h),"price_only":a,"rotated_volume":a*(norm(np.roll(v,1,axis=1))@h),"amplitude_only":a*(norm(np.abs(r))@h)}
x=np.array([[1.,-1.,1.,-1.]])
y=np.array([[1.,1.,3.,3.]])
assert np.allclose(area(x,y),0) and np.allclose(area(-x,y),0)
assert votes(x,y)["actual"][0]>0>votes(-x,y)["actual"][0]
def main(h,root):
    h=int(h); assert h in (3600,86400)
    root=Path(root); hourly=h==3600
    data=[root/"input"/f"BTCUSD_bitstamp_1min_{year}.csv.gz" for year in (2020,2021)]
    for p,s in zip(data,("cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")):sha(p,s)
    c=pd.concat([pd.read_csv(x,usecols=["datetime_utc","close","volume"]) for x in data])
    when=pd.DatetimeIndex(pd.to_datetime(c.datetime_utc,utc=True))
    when=(when.asi8//10**9 if str(when.dtype).startswith("datetime64[ns") else np.array(when.astype("datetime64[ns, UTC]").asi8)//10**9)+60
    assert np.all(np.diff(when)>0) and when[0]>start(2020) and when[-1]<=start(2022)
    src=root/("exotic54" if hourly else "daily39")/"private_predictions.npz"
    sha(src,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546" if hourly else "2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    with np.load(src,allow_pickle=False) as g:
        m=(g["t"]>=start(2020))&(g["t"]<start(2022))
        t,y,prior,p=(g[k][m] for k in ("t","y","prior","cut" if hourly else "additive"))
    y=y.astype(bool);orig=t-h
    target=orig[:,None]-h//4+np.arange(-4,1)*h//4
    idx=np.searchsorted(when,target)
    at=np.minimum(idx,len(when)-1)
    complete=np.all(when[at]==target,axis=1)
    # Verify entire minute path without interpolation.
    complete &= (at[:,-1]-at[:,0]==h//60)
    close=np.log(np.asarray(c.close)[at])
    d=np.diff(close,axis=1);d[~complete]=0
    vol=np.asarray(c.volume);assert np.all(vol>=0)
    acc=np.r_[0.,vol.cumsum()];v=np.diff(acc[at+1],axis=1);v[~complete]=0
    F=votes(d,v)
    M=t>=start(2021); A=~M
    assert M.sum()==(8760 if hourly else 365)
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    base=p>prior
    rng=np.random.default_rng(911);n=int(M.sum());b=24 if hourly else 7
    idx=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    ym=y[M];bm=base[M]
    w=ym[idx];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    assert (w0>0).all() and (w1>0).all()
    out=dict(monitor_n=n,train_n=int(A.sum()),complete_monitor=int(complete[M].sum()),complete_train=int(complete[A].sum()),baseline=score(ym,bm),arms={})
    for name,x in F.items():
        coeff=sorted([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*x>prior)[A]),abs(a),a))[0]
        q=(p+coeff*x>prior)[M]
        delta=q[idx].astype(int)-bm[idx].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(x[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
