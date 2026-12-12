from datetime import datetime
import csv,gzip,hashlib,sys,json,runpy
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
_,grammar=sys.argv;sys.argv=[grammar]
g=runpy.run_path(grammar);pins=g["pins"];token=g["token"]
data={}
for year,sha in pins.items():
    p=Path(f"input/BTCUSD_bitstamp_1min_{year}.csv.gz")
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    with gzip.open(p,"rt",newline="") as f:
        r=csv.reader(f);assert next(r)[:5]==["datetime_utc","open","high","low","close"]
        cur=[]
        for z in r:
            assert z[0]<"2022" and z[0].endswith("+00:00")
            s=int(datetime.fromisoformat(z[0]).timestamp())
            if s%3600==0:cur=[]
            if s%3600==len(cur)*60:cur.append(list(map(float,z[1:5])))
            if len(cur)==60 and s%3600==3540:data[s+60]=np.array(cur)
trim={t for t in data if datetime.utcfromtimestamp(t).strftime("%m-%d")>="01-08" and datetime.utcfromtimestamp(t).year in pins}
pres={}
for t in sorted(trim):
    if t-3600 not in data:continue
    a,old=data[t],data[t-3600]
    h,l=old[:,1].max(),old[:,2].min()
    x,z=token(a,h,l),token(a,h,l,5)
    assert (x is None)==(z is None)
    if x is None:pres[t]=(0,0,0,False);continue
    assert z[0] in (0,x[0])
    pres[t]=(-x[0],-z[0],int(a[-1,3]>a[0,0])-int(a[-1,3]<a[0,0]),True)
d,pin=tr.hourly(Path("."),54);t,y,p,q=[d[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and t.max()<1640995200
o=t-3600;y=y.astype(bool);base=q>p
ix=np.array([i for i,j in enumerate(o) if j in pres and t[i] in data])
assert all(bool(y[i])==(data[t[i]][-1,3]>data[o[i]][-1,3]) for i in ix)
cand=np.array([pres[o[i]] for i in ix])
m=o[ix].astype("datetime64[s]").astype("datetime64[M]");keys=np.unique(m);idx=np.searchsorted(keys,m);yy=y[ix];pv=p[ix]
draw=np.random.default_rng(20261212).integers(len(keys),size=(2000,len(keys)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def stat(v):
    h=v[ix]>pv
    c=np.stack([np.bincount(idx,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
bba,bboot=stat(q)
signals={"base":np.zeros(len(ix),int),"m1":cand[:,0],"m5":cand[:,1],"h1_body":cand[:,2],
 "lag":np.array([pres.get(o[i]-3600,(0,0,0,False))[0] for i in ix])}
out={}
for k,z in signals.items():
    h=q.copy();h[ix]=np.where(z!=0,np.clip(pv+z*np.maximum(abs(q[ix]-pv),.01),0,1),q[ix])
    s,boot=stat(h);pred=h>p
    out[k]=dict(ba=s,brier=float(np.mean((h[ix]-yy)**2)),closes=int(sum(z!=0)),fixed=int(sum((pred==y)&(base!=y))),harmed=int(sum((pred!=y)&(base==y))),
       d95=list(np.quantile(boot-bboot,[.025,.975])),full=float((pred[y].mean()+(~pred[~y]).mean())/2))
print(json.dumps(dict(n=len(ix),pair=int(sum(cand[:,3])),common_m1_m5=int(sum((cand[:,0]!=0)&(cand[:,1]!=0))),out=out),sort_keys=True))
