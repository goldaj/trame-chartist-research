#!/usr/bin/env python3
"""Frozen daily Binance realized-funding trial; never uses post-2021 data."""
import argparse,csv,datetime as dt,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit,logit
D=86400
PIN="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
MONTH=["2019-12"]+[f"{y}-{m:02d}" for y in (2020,2021) for m in range(1,13)]
def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def epoch(date):
    return int(np.datetime64(date,"s").astype("int64"))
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

def read_rates(root):
    series={}; status={}
    for m in MONTH:
        a=root/f"BTCUSDT-fundingRate-{m}.zip"
        try:
            expected,name=Path(str(a)+".CHECKSUM").read_text().split()
            if name.lstrip("*")!=a.name or sha(a)!=expected.lower():
                raise ValueError("checksum mismatch")
            with zipfile.ZipFile(a) as z:
                if z.namelist()!=[a.stem+".csv"]:raise ValueError("archive members")
                rs=list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode("utf-8-sig"))))
            if rs[0]!=["calc_time","funding_interval_hours","last_funding_rate"]:
                raise ValueError("schema")
            tmp={}; match={}; repeats=0
            next_month=str(np.datetime64(m,"M")+np.timedelta64(1,"M"))
            for line in rs[1:]:
                t,step,v=line
                q=int(t); step=int(step);v=float(v)
                if not epoch(m)*1000<=q<epoch(next_month)*1000 or not 1<=step<=24 or not np.isfinite(v):
                    raise ValueError("date, interval or amount")
                if q in match:
                    if match[q]!=line:raise ValueError("conflicting duplicate")
                    repeats+=1;continue
                match[q]=line
                tmp[q]=(v,step)
            if set(tmp)&set(series):raise ValueError("duplicate across monthly archives")
            series.update(tmp)
            status[m]={"rows":len(tmp),"duplicates":repeats,"sha256":expected}
        except (ValueError,OSError,zipfile.BadZipFile,IndexError) as e:
            status[m]={"excluded":str(e)}
    k=np.array(sorted(series),dtype=np.int64)
    v=np.asarray([series[a] for a in k])
    return k,v,status
def stage(root,market,t):
    T,R,identity=read_rates(root)
    X=np.full((len(t),6),np.nan)
    if not len(T):return X,identity,{}
    origin=t-D
    end=origin-60
    want=np.unique(np.r_[end,end-D])
    prices={}; hashes={}
    for yy in (2019,2020,2021):
        p=market/f"BTCUSD_bitstamp_1min_{yy}.csv.gz"
        hashes[yy]=sha(p)
        d=pd.read_csv(p,usecols=["datetime_utc","close"])
        stamp=pd.to_datetime(d["datetime_utc"],utc=True).to_numpy(dtype="datetime64[s]").astype("int64")+60
        assert stamp.min()>epoch(f"{yy}-01-01") and stamp.max()<=epoch(f"{yy+1}-01-01")
        j=np.isin(stamp,want)
        for k,v in zip(stamp[j],d["close"].to_numpy()[j],strict=True):
            if k in prices or not np.isfinite(v) or v<=0:raise ValueError("bad market close")
            prices[k]=v
    for j,o in enumerate(origin):
        I=np.searchsorted(T,(o-np.array([6,14])*3600)*1000,side="right")
        if min(I)<6 or end[j] not in prices or end[j]-D not in prices:continue
        obs=[]
        for i in I:
            clock=T[i-6:i]
            dates=np.diff(clock)/3600000
            if (dates<7.5).any() or (dates>8.5).any() or (R[i-6:i,1]!=8).any():break
            a=R[i-6:i,0]
            obs.append([np.median(a),np.median(np.abs(a)),
                (o*1000-clock[-1])/3600000,np.median(a[-3:])-np.median(a[:3])])
        if len(obs)!=2:continue
        X[j]=[*obs[0][:3],np.log(prices[end[j]]/prices[end[j]-D]),obs[0][3],obs[1][3]]
    return X,identity,hashes
def main(root,market,ref):
    assert sha(ref)==PIN
    with np.load(ref,allow_pickle=False) as z:t=z["t"]
    T0=epoch("2020-01-01");T1=epoch("2020-07-01");T2=epoch("2021-01-01");END=epoch("2022-01-01")
    selected=(t>=T0)&(t<END); assert t.max()<END
    t=t[selected]
    X,archives,hashes=stage(root,market,t)
    baseok=np.isfinite(X).all(1)
    group=np.searchsorted([T1,T2],t,side="right")
    controls=np.full(len(t),np.nan)
    weekday0=epoch("1970-01-05")
    weeks=(t-weekday0)//(7*D)
    seed=np.random.default_rng(1216)
    for k in (0,1,2):
        each=np.unique(weeks[group==k])
        valid=[week for week in each if (baseok&(weeks==week)&(group==k)).sum()==7]
        if len(valid)<2:continue
        perm=np.roll(valid,seed.integers(1,len(valid)))
        for week,donor in zip(valid,perm,strict=True):
            mask=(weeks==week)&(group==k)
            b=(weeks==donor)&(group==k)
            assert np.array_equal(((t[mask]-weekday0)//D)%7,((t[b]-weekday0)//D)%7)
            controls[mask]=X[b,4]
    ok=baseok&np.isfinite(controls)
    result={"archives":archives,"market_file_sha256":hashes,"coverage":{str(k):[int((ok&(group==k)).sum()),
                  int((group==k).sum())] for k in (0,1,2)}}
    if any(n<.85*m for n,m in result["coverage"].values()):
        result["stopped"]="coverage";return result
    with np.load(ref,allow_pickle=False) as z:
        y=z["y"][selected][ok];prior=z["prior"][selected][ok];p=z["additive"][selected][ok]
    X=X[ok];t=t[ok]; group=group[ok]; controls=controls[ok]
    off=logit(np.clip(p,.001,.999))
    train=(group==0)&(t+D<=t[group==1].min()-D)
    arms={"simple":X[:,:4],"funding6":X[:,:5],"funding14":X[:,[0,1,2,3,5]],
          "permuted":np.column_stack([X[:,:4],controls])}
    out={"twin":p,**{n:fit(x[train],y[train],off[train])(x,off) for n,x in arms.items()}}
    result["train_n"]=int(train.sum());result["results"]={}
    rng=np.random.default_rng(1216)
    for key,sel in [("2020H2",group==1),("2021",group==2),("pooled",group>0)]:
        Y=y[sel];hit=((p[sel]>prior[sel])==Y)
        reps=circular_bootstrap(t[sel],rng)
        baseline=np.asarray([ba(Y[j],hit[j]) for j in reps])
        scores={}
        for name,f in out.items():
            v=f[sel];h=((v>prior[sel])==Y)
            diff=np.asarray([ba(Y[j],h[j]) for j in reps])-baseline
            scores[name]={"n":len(Y),"ba":ba(Y,h),"brier":float(np.mean((v-Y)**2)),
               "repairs":int((h&~hit).sum()),"harms":int((hit&~h).sum()),
               "delta_ci95":np.nanquantile(diff,[.025,.975]).tolist()}
        result["results"][key]=scores
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path);p.add_argument("market",type=Path)
    p.add_argument("twin",type=Path)
    a=p.parse_args()
    print(json.dumps(main(a.archive,a.market,a.twin),indent=2,allow_nan=False))
