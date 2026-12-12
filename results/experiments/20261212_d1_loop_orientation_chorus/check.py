from pathlib import Path
from datetime import datetime,timezone
import json,sys,runpy
import numpy as np
from research.token_grammar import triscope as tr
from research.trame_parallel.valid_midnight_marker import check_midnight
g=runpy.run_path(sys.argv[1])
block,rawclose=g["block"],g["rawclose"]
D=86400;H=3600
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert len(t)==1826 and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
check_midnight(int(datetime(2021,11,7,tzinfo=timezone.utc).timestamp()))
assert all(t0%D==0 and all(t0-j*H in rawclose for j in range(48)) and bool(z)==(rawclose[t0]>rawclose[t0-D]) for t0,z in zip(t,y))
def day(z):
    wanted=[z-j*H for j in range(24)]
    if not all(i in block for i in wanted):return None
    votes=[block[i] for i in wanted if block[i] in (-1,1)]
    return int(np.sign(sum(votes))),bool(votes)
raw={i:day(i) for i in np.r_[o,o-D]}
ok=np.array([raw[i] is not None and raw[i-D] is not None for i in o])
y=y.astype(bool);base=(q>p)
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
train=ok&(t<dt("2018-12-25"));ev=ok&(o>=dt("2019-01-01"));assert not np.any(train&ev)
def adjust(states,yy):
    d={}
    keys=[(bool(b),s) for b,s in zip(base,states)]
    for i in np.flatnonzero(train):
        k=keys[i];a,n=d.get(k,(0,0));d[k]=(a+yy[i]-q[i],n+1)
    return np.clip(q+np.array([a/(n+24) if n>=12 else 0 for a,n in (d.get(k,(0,0)) for k in keys)]),0,1)
a=[(raw[i] or (0,False))[0] for i in o];lag=[(raw[i-D] or (0,False))[0] for i in o]
u=[(raw[i] or (0,False))[1] for i in o]
yp=y.copy();yp[ev]=~yp[ev]
arms={"TWIN":q}
for k,x in (("constant",[0]*len(q)),("closure",u),("orientation",a),("lag",lag)):
    arms[k]=adjust(x,y);assert np.array_equal(arms[k],adjust(x,yp))
m=o.astype("datetime64[s]").astype("datetime64[M]")
months,ix=np.unique(m[ev],return_inverse=True)
draw=np.random.default_rng(20261212).integers(len(months),size=(2000,len(months)))
yy=y[ev]
def stat(v):
    h=v[ev]>p[ev]
    c=np.stack([np.bincount(ix,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    ba=lambda a:(a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
_,ref=stat(q)
out={}
for k,v in arms.items():
    h=v>p;s,boot=stat(v)
    out[k]=dict(ba=float(s),ci=np.quantile(boot-ref,[.025,.975]).tolist(),brier=float(np.mean((v[ev]-yy)**2)),
                fixed=int(sum(ev&(h==y)&(base!=y))),harmed=int(sum(ev&(h!=y)&(base==y))))
print(json.dumps(dict(train=int(train.sum()),ev=int(ev.sum()),dates_nonnull=int(sum(ev&u)),
    states={str(k):int(np.sum(ev&(np.array(a)==k))) for k in (-1,0,1)},out=out),sort_keys=True))
