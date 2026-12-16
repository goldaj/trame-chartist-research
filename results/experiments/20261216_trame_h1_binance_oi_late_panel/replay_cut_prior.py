#!/usr/bin/env python3
"""Replay the frozen late-panel H+1 study. Public archives obtained separately."""
import argparse,csv,datetime as dt,hashlib,io,json,math,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
from fetch import DATES

PIN="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
def midnight(day):
    return int(dt.datetime.fromisoformat(day).replace(tzinfo=dt.timezone.utc).timestamp())
def unpack(p):
    expect,name=Path(str(p)+".CHECKSUM").read_text().split()
    if name.lstrip("*")!=p.name or hashlib.sha256(p.read_bytes()).hexdigest()!=expect.lower():
        raise ValueError(f"{p.name}: invalid checksum")
    with zipfile.ZipFile(p) as z:
        if len(z.namelist())!=1: raise ValueError(f"{p.name}: archive members")
        return list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode("utf-8-sig"))))
def read_day(root,day):
    lo=midnight(day); hi=lo+86400
    mr=unpack(root/f"BTCUSDT-metrics-{day}.zip")
    col=mr[0]
    if col[:4]!=["create_time","symbol","sum_open_interest","sum_open_interest_value"]:
        raise ValueError("unexpected metrics schema")
    q={}; exact={}; duplicates=0
    for row in mr[1:]:
        if len(row)!=len(col) or row[1]!="BTCUSDT": raise ValueError("metrics width or symbol")
        stamp=int(dt.datetime.fromisoformat(row[0]).replace(tzinfo=dt.timezone.utc).timestamp())
        val=float(row[2])
        if not (lo<=stamp<hi and stamp%300==0 and math.isfinite(val) and val>0):
            raise ValueError("metric date, cadence or quantity")
        if stamp in exact:
            if row!=exact[stamp]: raise ValueError("conflicting duplicate metrics")
            duplicates+=1; continue
        exact[stamp]=row; q[stamp]=math.log(val)
    rows=unpack(root/f"BTCUSDT-1h-{day}.zip")
    if rows[0][0]=="open_time": rows=rows[1:]
    bars={}; raw={}
    for row in rows:
        if len(row)!=12: raise ValueError("unexpected kline schema")
        o=int(row[0]); end=int(row[6])+1
        if not (lo*1000<=o<hi*1000 and o%3600000==0 and end-o==3600000):
            raise ValueError("kline date or duration")
        ts=end//1000
        if ts in raw:
            if row!=raw[ts]: raise ValueError("conflicting duplicate kline")
            continue
        raw[ts]=row
        a,b,v=float(row[1]),float(row[4]),float(row[5])
        if not (min(a,b)>0 and v>=0 and all(map(math.isfinite,(a,b,v)))):
            raise ValueError("invalid kline")
        ret=math.log(b/a); bars[ts]=(math.log1p(v),ret,abs(ret))
    vals={}
    for t in range(lo+10800,hi-3600,3600):
        s=[t-3600,t-7200,t-5400,t-9000]
        if s[0] in bars and all(j in q for j in s):
            vals[t]=(*bars[s[0]],q[s[0]]-q[s[1]],q[s[2]]-q[s[3]])
    return vals,duplicates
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
def main(root,baseline):
    all_days=[]; status={}
    for day in DATES:
        try:
            v,n=read_day(root,day)
            if not v: raise ValueError("no aligned origins")
            status[day]={"origins":len(v),"exact_duplicate_metrics":n}
            all_days.append(v)
        except (ValueError,OSError,zipfile.BadZipFile) as e:
            status[day]={"excluded":str(e)}; all_days.append({})
    if any(sum(bool(day) for day in all_days[i:i+6])<4 for i in (0,6,12)):
        return {"stopped":"coverage", "days":status}
    if hashlib.sha256(baseline.read_bytes()).hexdigest()!=PIN: raise ValueError("wrong CUT file")
    with np.load(baseline,allow_pickle=False) as d:
        T=d["t"]; assert T.max()<1640995200 and np.all(T%3600==0)
        ref={int(t)-3600:(bool(y),q,p) for t,y,q,p in zip(T,d["y"],d["prior"],d["cut"],strict=True)}
    rng=np.random.default_rng(1216)
    group=[]
    for i in (0,6,12):
        eligible=[m for m in all_days[i:i+6] if m]
        partner=rng.permutation(len(eligible))
        block=[]
        for j,m in enumerate(eligible):
            control={t%86400:v for t,v in eligible[partner[j]].items()}
            block.extend((t,k,*vals,control[t%86400][3],*ref[t])
                         for t,vals in sorted(m.items()) if t in ref and t%86400 in control
                         for k in (t//86400,))
        a=np.array(block)
        if len(np.unique(a[:,1]))<4:
            return {"stopped":"matched coverage","days":status}
        group.append(a)
    out={}
    tags={"price_volume":(2,3,4),"oi60":(2,3,4,5),
          "oi90":(2,3,4,6),"perm":(2,3,4,7)}
    tr=group[0]; models={}
    off=logit(np.clip(tr[:,-1],.001,.999))
    for k,j in tags.items(): models[k]=fit(tr[:,j],tr[:,-3],off)
    for k,a in zip(("2020","2021","pooled"),[group[1],group[2],np.concatenate(group[1:])]):
        y=a[:,-3].astype(bool); prior=a[:,-2]; p=a[:,-1]
        od=logit(np.clip(p,.001,.999))
        outcomes={"cut":p,**{name:models[name](a[:,idx],od) for name,idx in tags.items()}}
        ds=a[:,1]; bins=[np.flatnonzero(ds==d) for d in np.unique(ds)]
        reps=[np.concatenate([bins[j] for j in rng.integers(len(bins),size=len(bins))])
              for _ in range(2000)]
        out[k]={}
        for name,v in outcomes.items():
            z=stat(y,p,v,prior)
            d=np.array([ba(y[i],v[i],prior[i])-ba(y[i],p[i],prior[i]) for i in reps])
            z["delta_cut_ci95"]=np.nanquantile(d,[.025,.975]).tolist()
            out[k][name]=z
    return {"days":status,"matched_train_n":len(tr),"groups":out}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path);p.add_argument("cut_reference",type=Path)
    a=p.parse_args()
    print(json.dumps(main(a.archive,a.cut_reference),indent=2,allow_nan=False))
