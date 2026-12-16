#!/usr/bin/env python3
"""Frozen ordered-path-area trial; only local pre-2022 files."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit,logit
D=86400
PIN="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
def sha(p):
    with p.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def epoch(date):
    return int(np.datetime64(date,"s").astype("int64"))
def area(r):
    s=np.sum(np.abs(r),axis=1)
    w=np.arange(-5,6,2)
    num=r@w
    cum=np.cumsum(r,axis=1)
    other=5*cum[:,-1]-2*np.sum(cum[:,:-1],axis=1)
    assert np.allclose(num,other,rtol=0,atol=1e-12)
    return np.divide(num,5*s,out=np.zeros_like(num),where=s>0)
def fit(X,y,off):
    mu=X.mean(0); sd=X.std(0)
    sd[sd==0]=1
    Z=np.column_stack([np.ones(len(X)),(X-mu)/sd])
    def obj(w):
        t=off+Z@w
        return float(np.sum(np.logaddexp(0,t)-y*t)+np.sum(w[1:]**2))
    def grad(w):
        a=Z.T@(expit(off+Z@w)-y);a[1:]+=2*w[1:]
        return a
    z=minimize(obj,np.zeros(Z.shape[1]),jac=grad,method="BFGS",
               options={"maxiter":200,"gtol":1e-8})
    if not z.success and np.max(np.abs(grad(z.x)))>1e-5:
        raise ValueError("solver failed")
    return lambda x,o: expit(o+np.clip(z.x[0]+((x-mu)/sd)@z.x[1:],-.2,.2))
def ba(y,hit):
    return float((hit[y].mean()+hit[~y].mean())/2) if y.any() and not y.all() else float("nan")
def circular_bootstrap(t,rng):
    # Circular blocks of seven sequential calendar days, sampled separately by year.
    years=t.astype("datetime64[s]").astype("datetime64[Y]")
    groups=[t[years==year] for year in np.unique(years)]
    n=sum(len(g) for g in groups)
    mapped={i:j for j,i in enumerate(t)}
    result=[]
    for _ in range(2000):
        ids=[]
        for g in groups:
            ncal=(g[-1]-g[0])//D+1
            starts=rng.integers(ncal,size=(ncal+6)//7)
            grid=((starts[:,None]+np.arange(7))%ncal).ravel()[:ncal]
            ids.extend(mapped[a] for a in g[0]+grid*D if a in mapped)
        result.append(np.asarray(ids,dtype=int))
    return result
def main(data,ref):
    assert sha(ref)==PIN
    # Do not open labels until pre-decision feature calculations and coverage are frozen.
    with np.load(ref,allow_pickle=False) as d: t=d["t"]
    assert t.max()<epoch("2022-01-01") and np.all(t%D==0)
    origin=t-D
    end=origin-60
    want=end[:,None]-14400*np.arange(6,-1,-1)
    # File timestamps label candle opens; add one minute to get the actual close.
    requested=np.unique(want.ravel())
    matched={}; hashes={}
    for year in range(2016,2022):
        p=data/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
        hashes[str(year)]=sha(p)
        d=pd.read_csv(p,usecols=["datetime_utc","close"])
        stamp=pd.to_datetime(d["datetime_utc"],utc=True).to_numpy(dtype="datetime64[s]").astype("int64")+60
        assert stamp.min()>epoch(f"{year}-01-01") and stamp.max()<=epoch(f"{year+1}-01-01")
        select=np.isin(stamp,requested)
        for k,v in zip(stamp[select],d["close"].to_numpy()[select],strict=True):
            if k in matched or not np.isfinite(v) or v<=0: raise ValueError("bad exact close")
            matched[k]=v
    P=np.asarray([[matched.get(x,np.nan) for x in row] for row in want])
    ok=np.isfinite(P).all(1)
    assert np.max(want-origin[:,None])==-60
    year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    coverage={str(k):[int((ok&(year==k)).sum()),int((year==k).sum())] for k in range(2017,2022)}
    if any(n<.9*m for n,m in coverage.values()):
        return {"stopped":"coverage", "coverage":coverage,"files":hashes}
    t,origin,year=t[ok],origin[ok],year[ok]
    X=np.log(P[ok]); rr=np.diff(X)
    a=area(rr); activity=np.sum(np.abs(rr),axis=1)
    base=np.column_stack([np.log1p(activity),rr.sum(1),np.ptp(X,axis=1)])
    rng=np.random.default_rng(1216)
    perm=rng.permutation(6)
    assert not np.array_equal(perm,np.arange(6)) and not np.array_equal(perm,np.arange(5,-1,-1))
    ap=area(rr[:,perm])
    feats={"base":base,"unsigned":np.column_stack([base,np.abs(a)]),
           "ordered":np.column_stack([base,np.abs(a),a]),
           "shuffled":np.column_stack([base,np.abs(ap),ap])}
    with np.load(ref,allow_pickle=False) as z:
        y=z["y"][ok].astype(bool); p=z["additive"][ok]; prior=z["prior"][ok]
    off=logit(np.clip(p,.001,.999))
    train=(year==2017)&(t+D<=origin[year>=2018].min())
    forecast={"twin":p}
    for name,F in feats.items(): forecast[name]=fit(F[train],y[train],off[train])(F,off)
    outputs={}
    bootstrap=np.random.default_rng(1216)
    for yr in [2018,2019,2020,2021,"pooled"]:
        sel=(year>=2018) if yr=="pooled" else year==yr
        Y=y[sel]; basehit=((p[sel]>prior[sel])==Y)
        reps=circular_bootstrap(t[sel],bootstrap)
        base_rep=np.asarray([ba(Y[j],basehit[j]) for j in reps])
        out={}
        for name,f in forecast.items():
            va=f[sel];hit=((va>prior[sel])==Y)
            diff=np.asarray([ba(Y[j],hit[j]) for j in reps])-base_rep
            out[name]={"n":len(Y),"ba":ba(Y,hit),"brier":float(np.mean((va-Y)**2)),
               "repairs":int((hit&~basehit).sum()),"harms":int((basehit&~hit).sum()),
               "delta_ci95":np.nanquantile(diff,[.025,.975]).tolist()}
        outputs[str(yr)]=out
    return {"coverage":coverage,"fit_n":int(train.sum()),"files":hashes,
            "permutation":perm.tolist(),"results":outputs}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path);p.add_argument("twin",type=Path)
    a=p.parse_args()
    print(json.dumps(main(a.input,a.twin),indent=2,allow_nan=False))
