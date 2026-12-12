from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
H=3600
def parse(symbols):
    path=[(0,0)]
    for s in symbols:
        if s is None:
            path=[(0,0)]
            yield 2
            continue
        if s==(0,0):
            yield 2
            continue
        p=tuple(a+b for a,b in zip(path[-1],s))
        if p in path:
            k=path.index(p);cycle=path[k:]+[p]
            area=sum(a*d-b*c for (a,b),(c,d) in zip(cycle,cycle[1:]))
            path=path[:k+1]
            yield (area>0)-(area<0)
        else:
            path=(path+[p])[-24:]
            yield 2
a=[(1,0),(0,1),(-1,0),(0,-1)]
assert list(parse(a))==[2,2,2,1] and list(parse(a[::-1]))==[2,2,2,-1]
assert list(parse([(1,0),(-1,0)]))==[2,0]
assert list(parse(a[:2]+[None]+a[2:]))==[2]*5
assert sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
t0,c=read("H1",Path("input"),H)
vol=np.lib.stride_tricks.sliding_window_view(c[:,4],25)
signed=np.sign(c[24:,3]-c[23:-1,3]).astype(int)
good=t0[24:]-t0[:-24]==24*H
f=(vol[:,-1]>=np.median(vol[:,:24],axis=1))
bits=[(int(u),0) if b else (0,int(u)) for u,b in zip(signed,f)]
# Gaps always reset, regardless of the volume state.
bits=[s if ok else None for s,ok in zip(bits,good)]
sym=list(parse(bits))
for k in (168,10000,len(sym)-99):
    assert list(parse(bits[:k]))==sym[:k]
block=dict(zip(t0[24:],sym))
rr,pin=tr.hourly(Path("."),54);t,y,p,q=[rr[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
o=t-H
rawclose=dict(zip(t0,c[:,3]))
assert all(bool(z)==(rawclose[v]>rawclose[u]) for u,v,z in zip(o,t,y))
y=y.astype(bool);base=(q>p)
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
ok=np.array([i in block and i-H in block and i in rawclose and i-H in rawclose for i in o])
train=ok&(t<dt("2018-12-25"));ev=ok&(o>=dt("2019-01-01"));assert not np.any(train&ev)
def adjust(states,yy):
    d={}
    keys=[(bool(b),s) for b,s in zip(base,states)]
    for i in np.flatnonzero(train):
        k=keys[i];a,n=d.get(k,(0,0));d[k]=(a+yy[i]-q[i],n+1)
    return np.clip(q+np.array([a/(n+48) if n>=24 else 0 for a,n in (d.get(k,(0,0)) for k in keys)]),0,1)
a=[block.get(i,2) for i in o];lag=[block.get(i-H,2) for i in o];u=[i!=2 for i in a]
yp=y.copy();yp[ev]=~yp[ev]
arms={"CUT":q}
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
print(json.dumps(dict(train=int(train.sum()),ev=int(ev.sum()),states=dict((str(k),int(np.sum(ev&(np.array(a)==k)))) for k in (-1,0,1,2)),out=out),sort_keys=True))
