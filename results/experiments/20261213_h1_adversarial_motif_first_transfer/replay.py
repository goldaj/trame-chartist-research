import csv, gzip, hashlib, json, sys
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
D=86400
def year(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def q(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def parse(x,pat,k):
    a=[0,100,100]
    for i,c in enumerate(x):
        if c==0: continue
        b=[100,100,100]
        for j,s in enumerate(a):
            for d in (-1,1):
                u=j+int(d==pat[j])
                if u<3:b[u]=min(b[u],s+int(c!=d))
        a=b
        if min(a)>k: return 12-i
    return 0
def fs(x,k):
    return [parse(x,p,k) for p in ([1,-1,1],[-1,1,-1])]
def sb(y,p):
    return float((np.mean(p[y])+np.mean(~p[~y]))/2)
def main(raw,ref):
    q(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    z={}
    for Y,h in ((2020,"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532"),(2021,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")):
        fp=Path(raw)/f"BTCUSD_bitstamp_1min_{Y}.csv.gz";q(fp,h)
        with gzip.open(fp,'rt') as f:
            for r in csv.DictReader(f):
                t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())+60
                assert year(Y)<t<=year(Y+1) and t%60==0 and t not in z
                a,b=float(r["open"]),float(r["close"])
                z[t]=(int(b>a)-int(b<a)) if float(r["volume"])>0 else 0
    with np.load(ref,allow_pickle=False) as g:
        t,y,base,p=(g[k] for k in ("t","y","cut","prior"))
    assert np.all(t<year(2022))
    rows=t>=year(2020);t,y,base,p=(j[rows] for j in (t,y,base,p))
    bad=[]; X={k:[] for k in ("mix","naive","robust","reverse")}
    for i,close in enumerate(t):
        o=close-3600; s=[z.get(o-j*60) for j in range(11,-1,-1)]
        if any(v is None for v in s) or sum(v!=0 for v in s)<8:bad.append(i);continue
        nz=sum(v!=0 for v in s);f=[s.count(1)/nz,nz/12]
        for k,r in zip(X,(f,f+fs(s,0),f+fs(s,1),f+fs(s[::-1],1))):X[k].append(r)
    ok=~np.isin(np.arange(len(t)),bad)
    full=t>=year(2021)
    p0=base>p
    xx=t[ok];m=xx>=year(2021);a=~m; ym=y[ok].astype(bool)
    raw=lambda d:np.log(d/(1-d))
    off=(raw(base)-raw(p))[ok]
    assert np.isfinite(off).all() and len(set(ym[m]))==2
    groups=np.unique(((xx[m]//D+3)//7),return_inverse=True)[1]
    sel=np.random.default_rng(17).integers(0,groups.max()+1,size=(999,groups.max()+1))
    yy=ym[m]; baseline=p0[ok][m]; correct=baseline==yy
    row={"full_n":int(sum(full)),"full_CUT":sb(y[full].astype(bool),p0[full]),"train":int(sum(a)),"monitor":int(sum(m)),"mon_classes":np.bincount(yy.astype(int)).tolist(),"matched_CUT":sb(yy,baseline),"arms":{}}
    for k,Y in X.items():
        Y=np.asarray(Y); sd=Y[a].std(axis=0); ii=sd>0
        U=(Y[:,ii]-Y[a][:,ii].mean(axis=0))/sd[ii]
        W=U[a];b=np.zeros(W.shape[1])
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(off[a]+W@b,-40,40)))
            b-=np.linalg.solve((W.T*(fit*(1-fit)))@W+20*np.eye(len(b)),W.T@(fit-ym[a])+20*b)
        shift=U[m]@b
        pred=np.where(shift==0,baseline,off[m]+shift>0)
        eq=pred==yy; repair=eq&~correct; harm=~eq&correct
        e=repair.astype(int)-harm.astype(int)
        re=np.stack([np.bincount(groups,weights=v,minlength=groups.max()+1) for v in (e*~yy,e*yy,~yy,yy)],axis=1)
        w=re[sel].sum(axis=1)
        assert np.all(w[:,2:]>0)
        ci=np.quantile((w[:,0]/w[:,2]+w[:,1]/w[:,3])/2,[.025,.975])
        ff=p0.copy();ff[ok&full]=pred
        row["arms"][k]=dict(ba=sb(yy,pred),full_ba=sb(y[full].astype(bool),ff[full]),repair=int(repair.sum()),harm=int(harm.sum()),ci95=ci.tolist())
    print(json.dumps(row,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
