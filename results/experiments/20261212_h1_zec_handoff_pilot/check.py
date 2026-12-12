import runpy,sys,json
import numpy as np
from datetime import datetime,timezone
from pathlib import Path
from research.token_grammar import triscope as tr
_,gram,folder,manifest=sys.argv
sys.argv=[gram,folder,manifest]
u=runpy.run_path(gram)
H=u["H"];zc=u["zc"];rawclose=u["rawclose"]
rr,pin=tr.hourly(Path("."),54);t,y,p,q=[rr[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
o=t-H
assert all(bool(z)==(rawclose[v]>rawclose[w]) for w,v,z in zip(o,t,y))
y=y.astype(bool);base=(q>p)
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
ok=np.array([all(o0-j*H in zc and o0-j*H in rawclose for j in (1,2,3)) for o0 in o])
train=ok&(o>=dt("2021-01-01"))&(t<dt("2021-06-24"));ev=ok&(o>=dt("2021-07-01"))
assert train.sum()==4154 and ev.sum()==4401
events={u["start"]+i*H:(d,a,b,c,int(f=="A")) for i,d,f,a,b,c in u["t"]}
x=np.array([events.get(i,(0,0,0,0,0)) for i in o])
hit=x[:,0]>0
tx=train&hit;ex=ev&hit
assert sum(tx)>=90 and sum(ex)>=90
simple=base.astype(float)[:,None]
content=np.c_[simple,(x[:,0]-3),x[:,1]/3,x[:,2]/3,x[:,3]]
full=np.c_[content,x[:,4]]
def fit(a,lab):
    z=a[tx];mu=z.mean(0);scale=np.maximum(1,z.std(0))
    trainx=(z-mu)/scale;exx=(a[ex]-mu)/scale
    res=lab[tx]-q[tx]
    w=np.linalg.solve(trainx.T@trainx/len(z)+.1*np.eye(z.shape[1]),trainx.T@res/len(z))
    v=q.copy();v[ex]=np.clip(q[ex]+.5*(exx@w+res.mean()),0,1)
    return v
yp=y.copy();yp[ev]=~yp[ev]
arms={"CUT":q}
for k,a in (("cell",simple),("bag",content),("order",full)):
    arms[k]=fit(a,y);assert np.array_equal(arms[k],fit(a,yp))
arms["oracle"]=np.where(ex,y,q)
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
print(json.dumps(dict(train=int(sum(tx)),ev=int(sum(ex)),out=out),sort_keys=True))
