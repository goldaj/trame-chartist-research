#!/usr/bin/env python3
"""Frozen matched-day trade-size concentration pilot."""
import argparse,csv,datetime as dt,hashlib,io,json,math,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
D=["2020-03-08","2020-04-08","2020-04-15","2020-04-22","2020-09-15","2020-09-22","2021-09-15","2021-09-22"]
PIN="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
def midnight(day):return int(dt.datetime.fromisoformat(day).replace(tzinfo=dt.timezone.utc).timestamp())
def audit(root,day):
    lo=midnight(day); hi=lo+86400
    p=root/f"BTCUSDT-aggTrades-{day}.zip"
    h,name=Path(str(p)+".CHECKSUM").read_text().split()
    if name.lstrip("*")!=p.name or hashlib.sha256(p.read_bytes()).hexdigest()!=h.lower():
        raise ValueError("checksum")
    v={}; last=-1; prev=-1; rows=0; gaps=0
    with zipfile.ZipFile(p) as z:
        if z.namelist()!=[p.stem+".csv"]:raise ValueError("archive member/schema")
        with z.open(z.namelist()[0]) as blob:
            for row in csv.reader(io.TextIOWrapper(blob,encoding="utf-8-sig")):
                if len(row)!=8:raise ValueError("schema")
                i=int(row[0]);price=float(row[1]);q=float(row[2]);t=int(row[5])
                flag=row[6].lower()
                if i<=prev or t<last or not lo*1000<=t<hi*1000 or flag not in ("true","false") or not (math.isfinite(price) and math.isfinite(q) and min(price,q)>0):
                    raise ValueError("archive order, date or value")
                gaps+=(prev>=0 and i>prev+1);prev,last=i,t;rows+=1
                end=((t+60000)//3600000+1)*3600
                if not lo+3660<=end<hi:continue
                a=v.setdefault(end,[0.0,0.0,0,0,0.0,0.0,price,price])
                n=0 if flag=="false" else 1
                a[n]+=q;a[n+2]+=1;a[n+4]+=q*q;a[7]=price
    out={}
    for t,(buy,sell,nb,ns,sqb,sqs,op,cl) in v.items():
        if min(nb,ns,buy,sell,sqb,sqs)<=0:continue
        L=math.log(nb*sqb/(buy*buy))-math.log(ns*sqs/(sell*sell))
        F=(math.log1p(buy+sell),math.log1p(nb+ns),(buy-sell)/(buy+sell),math.log(cl/op))
        out[t]=(*F,L)
    return out,{"rows":rows,"agg_id_gaps":gaps,"sha256":h,"usable_hours":len(out)}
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
    fixes={int(t)-3600:k for k,t in enumerate(T)}
    notes={}; cov=[]
    for j,day in enumerate(D):
        try:
            u,notes[day]=audit(root,day)
            for t,vals in sorted(u.items()):
                if t in fixes and t-7200 in u:
                    cov.append((fixes[t],j,*vals,u[t-7200][-1]))
        except (ValueError,OSError,zipfile.BadZipFile) as e:
            notes[day]={"excluded":str(e)}
    covered={q[1] for q in cov}
    result={"days":notes}
    if not (set(range(8))<=covered):
        return {**result,"stopped":"coverage","matched_days":sorted(covered)}
    a=np.asarray(cov,dtype=float); sel=a[:,0].astype(int); day=a[:,1].astype(int)
    with np.load(ref,allow_pickle=False) as d:
        y=d["y"][sel];p=d["cut"][sel];prior=d["prior"][sel]
    base=a[:,2:6]; direct=a[:,6];lag=a[:,7]
    arms={"simple":base,"unsigned":np.column_stack([base,np.abs(direct)]),
          "oriented":np.column_stack([base,direct]),"delayed":np.column_stack([base,lag])}
    before=(day<4)&(T[sel]<=min(T[sel][day>=4])-3600)
    off=logit(np.clip(p,.001,.999))
    result["train_n"]=int(before.sum())
    out={"cut":p,**{n:fit(x[before],y[before],off[before])(x,off) for n,x in arms.items()}}
    rng=np.random.default_rng(1216)
    result["results"]={}
    for yname,m in [("2020",(day>=4)&(day<6)),("2021",day>=6),("pooled",day>=4)]:
        Y=y[m];P=p[m];Q=prior[m]
        segments=[np.flatnonzero(day[m]==d) for d in np.unique(day[m])]
        draws=[np.concatenate([segments[j] for j in rng.integers(len(segments),size=len(segments))]) for _ in range(2000)]
        result["results"][yname]={}
        for name,f in out.items():
            va=f[m]
            rr=stat(Y,P,va,Q)
            q=[ba(Y[ix],va[ix],Q[ix])-ba(Y[ix],P[ix],Q[ix]) for ix in draws]
            rr["delta_cut_ci95"]=np.nanquantile(q,[.025,.975]).tolist()
            result["results"][yname][name]=rr
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path);p.add_argument("cut",type=Path)
    a=p.parse_args()
    print(json.dumps(main(a.archive,a.cut),indent=2,allow_nan=False))
