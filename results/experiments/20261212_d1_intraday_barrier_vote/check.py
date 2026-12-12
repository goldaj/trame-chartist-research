import runpy,sys,json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.trame_parallel.valid_midnight_marker import check_midnight
_,h1,grammar=sys.argv;sys.argv=[h1,grammar];g=runpy.run_path(h1)
pres,data=g["pres"],g["data"]
D=86400;H=3600
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b" and len(t)==1826 and t.max()<1640995200
assert all(t0%D==0 for t0 in t)
check_midnight(int(o[-27]))
days={}
for k in sorted(x for x in pres if x%D==0):
    closes=range(k-D+H,k+H,H)
    if not all(j in pres for j in closes):continue
    daily=np.asarray([pres[i][:3] for i in closes]).sum(axis=0)
    days[k]=np.sign(daily)
ix=np.array([i for i,k in enumerate(o) if k in days and k-D in days and all(j in data for j in range(k+H,k+D+H,H))])
assert all(bool(y[i])==(data[int(t[i])][-1,3]>data[int(o[i])][-1,3]) for i in ix)
y=y.astype(bool);base=q>p
xx=np.array([days[o[i]] for i in ix])
sigs={"TWIN":np.zeros(len(ix),int),"m1":xx[:,0],"m5":xx[:,1],"h1_body":xx[:,2],
      "lag":np.array([days[o[i]-D][0] for i in ix])}
m=o[ix].astype("datetime64[s]").astype("datetime64[M]");keys=np.unique(m);idx=np.searchsorted(keys,m);yy=y[ix];pv=p[ix]
draw=np.random.default_rng(20261212).integers(len(keys),size=(2000,len(keys)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def stat(v):
    h=v[ix]>pv
    c=np.stack([np.bincount(idx,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
bba,bboot=stat(q)
out={}
for k,z in sigs.items():
    h=q.copy();h[ix]=np.where(z!=0,np.clip(pv+z*np.maximum(abs(q[ix]-pv),.01),0,1),q[ix])
    s,boot=stat(h);pred=h>p
    out[k]=dict(ba=s,brier=float(np.mean((h[ix]-yy)**2)),votes=int(sum(z!=0)),fixed=int(sum((pred==y)&(base!=y))),harmed=int(sum((pred!=y)&(base==y))),
       d95=list(np.quantile(boot-bboot,[.025,.975])),full=float((pred[y].mean()+(~pred[~y]).mean())/2))
print(json.dumps(dict(n=len(ix),m1_m5_dif=int(sum(xx[:,0]!=xx[:,1])),out=out),sort_keys=True))
