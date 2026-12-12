import csv, zipfile, io,sys
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
H=3600
folder=Path(sys.argv[1]);meta=json.loads(Path(sys.argv[2]).read_text())
zc={}
for m,e in meta["months"].items():
    if "sha256" not in e:continue
    name=f"ZECUSDT-1h-{m}.zip"
    raw=(folder/name).read_bytes();assert sha256(raw).hexdigest()==e["sha256"]
    n=len(zc)
    with zipfile.ZipFile(io.BytesIO(raw)) as z,z.open(name[:-4]+".csv") as f:
        for r in csv.reader(io.TextIOWrapper(f)):
            if not r:continue
            u=int(r[0]);v=int(r[6])
            if u%(H*1000)!=0 or v!=u+H*1000-1 or datetime.fromtimestamp(u/1000,timezone.utc).strftime("%Y-%m")!=m:continue
            i=u//1000+H
            assert i not in zc and i<=1640995200 and float(r[4])>0
            zc[i]=float(r[4])
    assert len(zc)-n==e["rows"]
assert len(zc)==meta["h1"] and len(zc)>4500
assert sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
t0,c=read("H1",Path("input"),H)
from research.trame_parallel.valid_midnight_marker import check_midnight
D=86400
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert len(t)==1826 and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
rawclose=dict(zip(t0,c[:,3]))
check_midnight(int(datetime(2021,11,7,tzinfo=timezone.utc).timestamp()))
assert all(t0%D==0 and all(t0-j*H in rawclose for j in range(48)) and bool(z)==(rawclose[t0]>rawclose[t0-D]) for t0,z in zip(t,y))
y=y.astype(bool);base=q>p
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
ok=np.array([all(o0-j*H in zc and o0-j*H in rawclose for j in range(1,50)) for o0 in o])
train=ok&(o>=dt("2021-01-01"))&(t<dt("2021-06-24"));ev=ok&(o>=dt("2021-07-01"))
assert train.sum()>120 and ev.sum()>130 and not np.any(train&ev)
def senses(i,lag):
    a=i-lag*H;b=a-D
    if not all(j in zc and j in rawclose for j in (a,b)):return (0,0)
    x=int(np.sign(rawclose[a]-rawclose[b]));z=int(np.sign(zc[a]-zc[b]))
    return x, (0 if x*z==0 else 1 if x==z else -1)
def adjust(states,yy):
    d={}
    keys=[(bool(b),s) for b,s in zip(base,states)]
    for i in np.flatnonzero(train):
        k=keys[i];a,n=d.get(k,(0,0));d[k]=(a+yy[i]-q[i],n+1)
    return np.clip(q+np.array([a/(n+24) if n>=12 else 0 for a,n in (d.get(k,(0,0)) for k in keys)]),0,1)
fresh=[senses(i,1) for i in o];lag=[senses(i,25) for i in o]
yp=y.copy();yp[ev]=~yp[ev]
arms={"TWIN":q}
for k,x in (("constant",[0]*len(o)),("btc",[f[0] for f in fresh]),("rel",fresh),("lag",[(f[0],z[1]) for f,z in zip(fresh,lag)])):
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
print(json.dumps(dict(train=int(train.sum()),ev=int(ev.sum()),states={k:int(sum(ev[i] and f[1]==k for i,f in enumerate(fresh))) for k in (-1,0,1)},out=out),sort_keys=True))