#!/usr/bin/env python3
"""Frozen matched cross-collateral bases; only pre-2022 origins."""
import argparse,csv,hashlib,io,json,math,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
M=('2020-09','2020-10','2020-11','2020-12','2021-05','2021-09')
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
                         d[0],d[0]-d[2],d[2],d[2]-d[4]))
        keep.append(j)
    ix=np.asarray(keep,dtype=int);a=np.asarray(features)
    yl=tags[ix]
    groups={"2020":("2020-12",),"2021":("2021-05","2021-09")}
    c={k:[int(np.isin(yl,v).sum()),int(np.isin(tags,v).sum())] for k,v in groups.items()}
    result={"archives":att,"coverage":c}
    if not len(ix) or any(x<.9*y for x,y in c.values()):return {**result,"stopped":"coverage"}
    test=~np.isin(yl,M[:3])
    tr=np.isin(yl,M[:3])&(T[ix]<=origin[ix][test].min())
    if len(set(yl[tr]))<2:return {**result,"stopped":"TRAIN support"}
    with np.load(ref,allow_pickle=False) as z:
        y=z["y"][ix];p=z["cut"][ix];prior=z["prior"][ix]
    F={"unsigned":a[:,:4],"signed":a[:,:6],"delayed":a[:,[0,1,2,3,6,7]]}
    off=logit(np.clip(p,.001,.999))
    out={"cut":p,**{n:fit(x[tr],y[tr],off[tr])(x,off) for n,x in F.items()}}
    result["train_n"]=int(tr.sum())
    rng=np.random.default_rng(1216)
    result["results"]={}
    for k,m in (("2020",np.isin(yl,groups["2020"])),("2021",np.isin(yl,groups["2021"])),("pooled",test)):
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
