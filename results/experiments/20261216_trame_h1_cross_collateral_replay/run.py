#!/usr/bin/env python3
"""Frozen matched cross-collateral bases; only pre-2022 origins."""
import argparse,csv,hashlib,io,json,math,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
M=('2020-09','2020-10','2020-11','2021-01','2021-08')
ORIGINAL={"cm-markPriceKlines-BTCUSD_PERP-2020-09":"c00ab1cbf849afc9a73b19a40a5fdb36a7c02d1cffb94eadf6a4ee37ef735f7e","cm-indexPriceKlines-BTCUSD-2020-09":"4b58db4ae8f8c838891e26ecf418727bcbf1629b186eef87f456f66c5f6af2e9","um-markPriceKlines-BTCUSDT-2020-09":"cc9895f87e3463858fc76b4e85eac86a7ac5970fdec5991bec319ea9e9a7b60a","um-indexPriceKlines-BTCUSDT-2020-09":"6ea7f10d3956a91ec4d4e67da246f2536f861f14b07c915126bedf718392b4ee","cm-markPriceKlines-BTCUSD_PERP-2020-10":"c6aa0e45c3b97bcd66b6e5e181c4ea8ba671040c28dfb879301d4318a7742cdf","cm-indexPriceKlines-BTCUSD-2020-10":"d2a149cb6cd0d3de24ff7d5de0113ab527ec51492a1474b76bd7d2efe0937861","um-markPriceKlines-BTCUSDT-2020-10":"50e4a24e195bc226add515835532e229d910ea73068cec0c519b1bc1ed8e6033","um-indexPriceKlines-BTCUSDT-2020-10":"d99dbb27fb47063c80fa9fb35340699a3ee325e531fe9106d3085b5652df9b4a","cm-markPriceKlines-BTCUSD_PERP-2020-11":"32d072f90e53cb9ec0888913c9f4f766cb13a3cc08082e76a57aeb613bd95967","cm-indexPriceKlines-BTCUSD-2020-11":"32feac844f4f401fc581dfae6599794a2b94e64316b878d82bcda9f8e1742352","um-markPriceKlines-BTCUSDT-2020-11":"869e694ca769b5f29dd3ce1ac8933b60c1c3d981001c7a94e270a76603fe351d","um-indexPriceKlines-BTCUSDT-2020-11":"571a9932fe3275bea9375dd8eed451a814cdf023434660258a80f46b678b3264"}
S=(('cm','markPriceKlines','BTCUSD_PERP'),('cm','indexPriceKlines','BTCUSD'),
   ('um','markPriceKlines','BTCUSDT'),('um','indexPriceKlines','BTCUSDT'))
PIN="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
def epoch(date):return int(np.datetime64(date,"s").astype("int64"))
def parse(root,m,src):
    venue,kind,sym=src
    name=f"{sym}-1h-{m}.zip"
    p=root/f"{venue}-{kind}-{name}"
    h,n=Path(str(p)+".CHECKSUM").read_text().split()
    if name!=n.lstrip("*") or h.lower()!=hashlib.sha256(p.read_bytes()).hexdigest():
        raise ValueError("checksum")
    lo=epoch(m)*1000; hi=int((np.datetime64(m,"M")+np.timedelta64(1,"M")).astype("datetime64[s]").astype("int64"))*1000
    out={};prv=-1
    with zipfile.ZipFile(p) as z:
        if z.namelist()!=[name[:-4]+".csv"]:raise ValueError("bad archive member")
        with z.open(z.namelist()[0]) as blob:
            R=csv.reader(io.TextIOWrapper(blob,encoding="utf-8-sig"))
            for rr in R:
                if rr[0]=="open_time":continue
                if len(rr)!=12:raise ValueError("schema")
                t=int(rr[0]); end=int(rr[6])+1; c=float(rr[4])
                if not(lo<=t<hi and end-t==3600000 and t%3600000==0 and t>prv and math.isfinite(c) and c>0):
                    raise ValueError("invalid bar")
                prv=t;out[end//1000]=c
    return out,{"rows":len(out),"sha256":h}
def fit(X,y,off):
    mu=X.mean(0); sd=X.std(0); sd[sd==0]=1
    Z=np.column_stack([np.ones(len(X)),(X-mu)/sd])
    def obj(w):
        t=off+Z@w
        return float(np.sum(np.logaddexp(0,t)-y*t)+np.sum(w[1:]**2))
    def grad(w):
        a=Z.T@(expit(off+Z@w)-y); a[1:]+=2*w[1:]
        return a
    res=minimize(obj,np.zeros(Z.shape[1]),jac=grad,method="BFGS",
                 options={"maxiter":200,"gtol":1e-8})
    if not res.success and np.max(np.abs(grad(res.x)))>1e-5:
        raise ValueError("fit failed to converge")
    return lambda x,o: expit(o+np.clip(res.x[0]+((x-mu)/sd)@res.x[1:],-.2,.2))
def ba(y,s,prior):
    if not y.any() or y.all(): return float("nan")
    return float(((s[y]>prior[y]).mean()+(s[~y]<=prior[~y]).mean())/2)
def stat(y,cut,p,prior):
    c=(cut>prior)==y; m=(p>prior)==y
    return {"n":len(y),"ba":ba(y,p,prior),"brier":float(np.mean((p-y)**2)),
            "repairs":int((~c&m).sum()),"harms":int((c&~m).sum())}

def main(root,ref):
    assert hashlib.sha256(ref.read_bytes()).hexdigest()==PIN
    with np.load(ref,allow_pickle=False) as d:T=d["t"]
    assert T.max()<1640995200 and np.all(T%3600==0)
    origin=T-3600
    obs=[{} for s in S]; att={}
    for m in M:
        for i,s in enumerate(S):
            tag="-".join((*s,m))
            try:
                v,att[tag]=parse(root,m,s)
                if v.keys()&obs[i].keys():raise ValueError("boundary duplicate")
                obs[i].update(v)
            except (ValueError,OSError,zipfile.BadZipFile) as e:
                att[tag]={"excluded":str(e)}
    identical=set.intersection(*(set(a) for a in obs))
    basis={t:(math.log(obs[0][t]/obs[1][t]),math.log(obs[2][t]/obs[3][t])) for t in identical}
    tags=origin.astype("datetime64[s]").astype("datetime64[M]").astype(str)
    cand=np.isin(tags,M)
    keep=[]; features=[]
    for j in np.flatnonzero(cand):
        t=origin[j]; stamps=[t-k*3600 for k in range(1,6)]
        if not all(s in basis for s in stamps):continue
        X=np.array([basis[s] for s in stamps])
        u=X.mean(1);d=X[:,0]-X[:,1]
        features.append((u[0],u[0]-u[2],abs(d[0]),abs(d[0])-abs(d[2]),
                         u[2],u[2]-u[4],abs(d[2]),abs(d[2])-abs(d[4])))
        keep.append(j)
    ix=np.asarray(keep,dtype=int);a=np.asarray(features)
    yl=tags[ix]
    groups={"2021-01":("2021-01",),"2021-08":("2021-08",)}
    c={k:[int(np.isin(yl,v).sum()),int(np.isin(tags,v).sum())] for k,v in groups.items()}
    result={"archives":att,"coverage":c}
    if not len(ix) or any(x<.9*y for x,y in c.values()):return {**result,"stopped":"coverage"}
    test=~np.isin(yl,M[:3])
    tr=np.isin(yl,M[:3])&(T[ix]<=origin[ix][test].min())
    if int(tr.sum()) != 2178 or any(att.get(k,{}).get("sha256")!=v for k,v in ORIGINAL.items()):
        return {**result,"stopped":"TRAIN fingerprints/support"}
    with np.load(ref,allow_pickle=False) as z:
        y=z["y"][ix];p=z["cut"][ix];prior=z["prior"][ix]
    off=logit(np.clip(p,.001,.999))
    frozen=fit(a[tr,:4],y[tr],off[tr])
    out={"cut":p,"unsigned":frozen(a[:,:4],off),"delayed":frozen(a[:,4:],off)}
    result["train_n"]=int(tr.sum())
    rng=np.random.default_rng(1216)
    result["results"]={}
    for k,m in (("2021-01",np.isin(yl,groups["2021-01"])),("2021-08",np.isin(yl,groups["2021-08"])),("pooled",test)):
        Y=y[m];P=p[m];Q=prior[m]
        week=(origin[ix][m]-4*86400)//604800
        bins=[np.flatnonzero(week==j) for j in np.unique(week)]
        draws=[np.concatenate([bins[j] for j in rng.integers(len(bins),size=len(bins))]) for _ in range(2000)]
        result["results"][k]={}
        for n,f in out.items():
            va=f[m]
            rr=stat(Y,P,va,Q)
            q=[ba(Y[j],va[j],Q[j])-ba(Y[j],P[j],Q[j]) for j in draws]
            rr["delta_cut_ci95"]=np.nanquantile(q,[.025,.975]).tolist()
            result["results"][k][n]=rr
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path);p.add_argument("cut",type=Path)
    a=p.parse_args()
    print(json.dumps(main(a.archive,a.cut),indent=2,allow_nan=False))
