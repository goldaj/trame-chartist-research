from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
assert sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
t0,c=read("H1",Path("input"),3600)
rawclose=dict(zip(t0,c[:,3]))
vol=dict(zip(t0,c[:,4]))
D=86400;H=3600
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert len(t)==1826 and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
check_midnight(int(datetime(2021,11,7,tzinfo=timezone.utc).timestamp()))
assert all(t0%D==0 and all(t0-j*H in rawclose for j in range(48)) and bool(z)==(rawclose[t0]>rawclose[t0-D]) for t0,z in zip(t,y))
def word(v):
    a=b=c=d=ch=0
    for i in range(4):
        for j in range(i+1,4):
            u,w=np.sign(np.subtract(v[j],v[i]))
            a+=int(u);b+=int(w);c+=int(u*w>0);d+=int(u*w==0)
    dom=lambda i,j:all(x<y for x,y in zip(v[i],v[j]))
    ch=sum(dom(i,j) and dom(j,k) for i in range(4) for j in range(4) for k in range(4))
    return (a/6,b/6,c/6,d/6),ch/4
assert word(list(zip(range(4),[2,0,1,3])))==((1,1/3,2/3,0),.25)
assert word(list(zip(range(4),[1,0,3,2])))==((1,1/3,2/3,0),0)
def day(o):
    if not all(o-j*H in rawclose for j in range(25)):return None
    b=[]
    for i in range(4):
        k=o-(3-i)*6*H
        b.append((abs(np.log(rawclose[k]/rawclose[k-6*H])),sum(vol[k-j*H] for j in range(6))))
    return word(b)
raw={i:day(i) for i in np.r_[o,o-D]}
ok=np.array([raw[i] is not None and raw[i-D] is not None for i in o])
y=y.astype(bool);base=(q>p)
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
train=ok&(t<dt("2018-12-25"));ev=ok&(o>=dt("2019-01-01"));assert not np.any(train&ev)
none=((0,0,0,0),0)
x=np.c_[base.astype(float),[(raw[i] or none)[0] for i in o]]
now=[(raw[i] or none)[1] for i in o];lag=[(raw[i-D] or none)[1] for i in o]
yp=y.copy();yp[ev]=~yp[ev]
arms={"TWIN":q[ev]}
for k,a in (("marginal",x),("chain",np.c_[x,now]),("lag",np.c_[x,lag])):
    arms[k]=tr.fit(a,q,y,train,ev)
    assert np.array_equal(arms[k],tr.fit(a,q,yp,train,ev))
m=o.astype("datetime64[s]").astype("datetime64[M]")
months,ix=np.unique(m[ev],return_inverse=True)
draw=np.random.default_rng(20261212).integers(len(months),size=(2000,len(months)))
yy=y[ev]
def stat(v):
    h=v>p[ev]
    c=np.stack([np.bincount(ix,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    ba=lambda a:(a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
_,ref=stat(arms["marginal"])
out={}
z0=arms["marginal"]>p[ev]
for k,v in arms.items():
    h=v>p[ev];s,boot=stat(v)
    out[k]=dict(ba=float(s),ci=np.quantile(boot-ref,[.025,.975]).tolist(),brier=float(np.mean((v-yy)**2)),
                fixed=int(sum((h==yy)&(z0!=yy))),harmed=int(sum((h!=yy)&(z0==yy))))
print(json.dumps(dict(train=int(train.sum()),ev=int(ev.sum()),chain_days=int(sum(ev&(np.array(now)>0))),
    calls_vs_marginal=int(sum((arms["chain"]>p[ev])!=z0)),out=out),sort_keys=True))
