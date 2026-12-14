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
    M=t>=start(2021);orig=orig[M];p=p[M];prior=prior[M];y=y[M].astype(bool)
    vols=np.asarray(c.volume);assert np.all(vols>=0)
    acc=np.r_[0.,vols.cumsum()];cl=np.asarray(c.close)
    vals=[];oks=[]
    for minutes in (0,1,5):
        target=orig[:,None]-(h if hourly else h//4)-60*minutes+np.arange(-4,1)*h//4
        idx=np.searchsorted(when,target);at=np.minimum(idx,len(when)-1)
        good=np.all(when[at]==target,axis=1)&(at[:,-1]-at[:,0]==h//60)
        d=np.diff(np.log(cl[at]),axis=1);v=np.diff(acc[at+1],axis=1)
        d[~good]=0;v[~good]=0
        z=votes(d,v)["actual"];vals.append(z);oks.append(good)
        if minutes==0:
            turned=votes(np.roll(d,2,axis=1),np.roll(v,2,axis=1))["actual"]
            assert np.allclose(z,-turned,rtol=0,atol=1e-14)
    common=oks[0]&oks[1]&oks[2]
    base=p>prior
    alpha=-.02 if hourly else 0
    score=lambda y,q:(q[y].mean()+(~q[~y]).mean())/2
    def hard(x):return np.where(abs(x)>1e-12,np.sign(x),0)
    first=(p+alpha*np.where(common,vals[0],0)>prior)
    out=dict(n=len(y),common=int(common.sum()),baseline=score(y,base),original=score(y,first),arms={})
    assert np.isclose(out["original"],.5372673198899789 if hourly else .5569759057862165,rtol=0,atol=1e-12)
    for minute,z in zip((1,5),vals[1:]):
        q=p+alpha*np.where(common,z,0)>prior
        a,b=hard(vals[0]),hard(z)
        out["arms"][minute]=dict(score=score(y,q),sign_changes=int(((a!=b)&common).sum()),oppositions=int(((a*b<0)&common).sum()),decision_changes=int((q!=first).sum()),repairs=int(((first!=y)&(q==y)).sum()),new_errors=int(((first==y)&(q!=y)).sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
