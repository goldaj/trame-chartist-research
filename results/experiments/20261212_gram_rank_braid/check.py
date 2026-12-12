from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import math, sys, json, hashlib
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight

def braid(arr,strict):
    states=[];out=[];prev=None;seq=[];idle=0
    for i,(r,connected) in enumerate(arr):
        if not connected or r is None or prev is None:
            seq=[];idle=0
        elif r==prev:
            idle+=1
            if idle>2:seq=[]
        else:
            idle=0
            j=next((k for k in (0,1) if r==prev[:k]+prev[k:k+2][::-1]+prev[k+2:]),None)
            if j is None:seq=[]
            else:
                if strict and seq and j==seq[-1][0]:seq=[]
                seq.append((j,i))
                if len(seq)==3:
                    out.append((i,i-seq[0][1]+1,tuple(k for k,a in seq)))
                    seq=[]
        states.append(len(seq)>=2)
        prev=r
    return states,out
a=[((0,1,2),True),((1,0,2),True),((1,2,0),True),((2,1,0),True)]
b=[((0,1,2),True),((1,0,2),True),((0,1,2),True),((1,0,2),True)]
assert len(braid(a,True)[1])==1 and not braid(b,True)[1] and len(braid(b,False)[1])==1
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="4b589238fb020d30ea5cd80c706e9a9541b18518d0f7bb6524df7a92148ff22d"
rows=json.loads(raw)
arr=[];last=None
for t,*vv in rows:
    d=date.fromisoformat(t);now=vv[:3];old=vv[3:]
    assert d+timedelta(days=1)<date(2022,1,1)
    con=last is not None and 0<(d-last).days<=4 and old==lastnow
    x=tuple(math.log(v/p) for v,p in zip(now,old))
    arr.append((tuple(sorted(range(3),key=x.__getitem__)) if len(set(x))==3 else None,con))
    last=d;lastnow=now
from statistics import median
sm,sc=braid(arr,True);om,oc=braid(arr,False)
for mode,(states,completed) in ((True,(sm,sc)),(False,(om,oc))):
    for i in range(len(arr)+1):
        assert braid(arr[:i],mode)==(states[:i],[z for z in completed if z[0]<i])
print(json.dumps(dict(gaps=sum(not c for _,c in arr),tie=sum(r is None for r,c in arr),
    strict=len(sc),witness=len(oc),overlap=len({z[0] for z in sc}&{z[0] for z in oc}),
    median_strict=median(z[1] for z in sc) if sc else None,median_witness=median(z[1] for z in oc) if oc else None)))
D=86400;H=3600
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
block={dt(r[0])+D:(s,o,False) for r,s,o in zip(rows,sm,om)}
closes=[z[0] for z in sc]
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert len(t)==1826 and t.max()<dt("2022-01-01") and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
u,v=read("H1",Path("input"),H);cx=dict(zip(u,v[:,3]))
check_midnight(dt("2021-11-07"))
assert all(t0%D==0 and all(t0-j*H in cx for j in range(48)) and bool(z)==(cx[t0]>cx[t0-D]) for t0,z in zip(t,y))
mask=np.array([i in block for i in o]);base=q>p;y=y.astype(bool);yp=y.copy()
train=mask&(o>=dt("2017-01-01"))&(t<dt("2018-12-25"))
ev=mask&(o>=dt("2019-01-01"));yp[ev]=~yp[ev]
assert train.sum()>450 and ev.sum()>700
def fit(keys,lab):
    vv={}
    for i in np.flatnonzero(train):
        k=keys[i];s,n=vv.get(k,(0.,0));vv[k]=(s+lab[i]-q[i],n+1)
    w={k:s/(n+24) for k,(s,n) in vv.items() if n>=12}
    r=q.copy()
    for i in np.flatnonzero(ev):r[i]=np.clip(q[i]+w.get(keys[i],0),0,1)
    return r
arms={"TWIN":q}
for k,j in (("constant",None),("braid",0),("three_swaps",1)):
    keys=[(bool(b),False if j is None else block.get(i,(False,False,False))[j]) for b,i in zip(base,o)]
    arms[k]=fit(keys,y);assert np.array_equal(arms[k],fit(keys,yp))
m=o.astype("datetime64[s]").astype("datetime64[M]");keys=np.unique(m[ev]);idx=np.searchsorted(keys,m[ev]);yy=y[ev]
draw=np.random.default_rng(20261212).integers(len(keys),size=(2000,len(keys)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def stat(v):
    h=v[ev]>p[ev]
    c=np.stack([np.bincount(idx,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
bba,bboot=stat(q);res={}
for k,v in arms.items():
    h=v>p;s,boot=stat(v)
    res[k]=dict(ba=s,brier=float(np.mean((v[ev]-yy)**2)),fixed=int(sum(ev&(h==y)&(base!=y))),harmed=int(sum(ev&(h!=y)&(base==y))),
                d95=list(np.quantile(boot-bboot,[.025,.975])))
e=np.isin(o,[dt(rows[i][0])+D for i in closes]);oracle=np.where(e,y,base)
print(json.dumps(dict(train=int(train.sum()),monitor=int(ev.sum()),strict_open=int(sum(ev&np.array([block.get(i,(False,False,False))[0] for i in o]))),out=res,full_oracle=float((oracle[y].mean()+(~oracle[~y]).mean())/2),oracle_support=int(e.sum()),oracle_repairs=int(sum(e&(base!=y)))),sort_keys=True))
