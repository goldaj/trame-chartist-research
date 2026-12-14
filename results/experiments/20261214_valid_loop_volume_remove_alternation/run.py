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
    return {"actual":area(r,v),"rotated_volume":area(r,np.roll(v,1,axis=1)),"amplitude_only":area(r,np.abs(r))}
x=np.array([[1.,-1.,-1.,1.]])
y=np.array([[1.,1.,3.,3.]])
assert not np.allclose(area(x,y),0)
assert np.allclose(area(x,y),area(7*x,9*y))
assert np.allclose(area(x,y),-area(x[:,::-1],y[:,::-1]))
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
    target=orig[:,None]-(h if hourly else h//4)+np.arange(-4,1)*h//4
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
    M=t>=start(2021);d=d[M];v=v[M];p=p[M];prior=prior[M];y=y[M];absent=~complete[M]
    assert len(y)==(8760 if hourly else 365)
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    x=d-d.mean(axis=1,keepdims=True);z=v-v.mean(axis=1,keepdims=True)
    alt=np.array([1.,-1.,1.,-1.])
    rx=x-(x@alt/4)[:,None]*alt
    rz=z-(z@alt/4)[:,None]*alt
    a,b=np.triu_indices(4,1)
    raw=lambda A,B:(A[:,a]*B[:,b]-A[:,b]*B[:,a]).sum(axis=1)
    un=raw(x,z);rv=raw(rx,rz)
    assert np.allclose(un,rv,rtol=1e-10,atol=1e-11)
    den=np.abs(rx).sum(axis=1)*np.abs(rz).sum(axis=1)
    old=area(d,v);new=np.divide(un,den,out=np.zeros_like(un),where=den>0)
    assert np.max(np.abs(new))<=1+1e-12
    assert np.all(new[absent]==0)
    effective=(np.abs(old)>1e-12)&(np.abs(new)>1e-12)
    assert np.all(np.sign(old[effective])==np.sign(new[effective]))
    alpha=.01 if hourly else -.01
    base=p>prior;a=p+alpha*old>prior;b=p+alpha*new>prior
    out=dict(n=len(y),coefficient=alpha,scores=dict(baseline=score(y,base),original=score(y,a),without_alternation=score(y,b)),token_changes=int((abs(new-old)>1e-12).sum()),probability_changes=int((abs(alpha*(new-old))>1e-12).sum()),direction_changes=int((a!=b).sum()),repairs=int(((a!=y)&(b==y)).sum()),new_errors=int(((a==y)&(b!=y)).sum()))
    assert np.isclose(out["scores"]["original"],.537276860740957 if hourly else .5569759057862165,rtol=0,atol=1e-12)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
