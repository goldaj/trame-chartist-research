from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import numpy as np,sys,json,math,runpy
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
_,grammar,source=sys.argv;sys.argv=[grammar,source];g=runpy.run_path(grammar)
raw=Path(source).read_bytes()
assert sha256(raw).hexdigest()=="def7d70cc558ccd52880cf6aa651fde5f0fd73213c824b0aff8873106ab750e4"
rows=json.loads(raw)
def dt(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
D=86400;H=3600
fresh={};amp=unit=0
for i,(t,a,b) in enumerate(rows):
    if dt(t)+D>=dt("2022-01-01"):break
    z=round(1e4*math.log(a/b))
    amp=max(0,amp+z);unit=max(0,unit+int(z>0)-int(z<0))
    arr=g["x"][:i+1];assert (g["parse"](arr,"area")[1] is not None)==(amp>0)
    assert (g["parse"](arr,"unit")[1] is not None)==(unit>0)
    fresh[dt(t)//D+1]=(z>0,amp>0,unit>0)
assert len(fresh)==2077
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D;tg=o//D
assert len(t)==1826 and t.max()<dt("2022-01-01") and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
u,v=read("H1",Path("input"),H);cx=dict(zip(u,v[:,3]))
check_midnight(dt("2021-11-07"))
assert all(t0%D==0 and all(t0-j*H in cx for j in range(48)) and bool(z)==(cx[t0]>cx[t0-D]) for t0,z in zip(t,y))
mask=np.array([i in fresh and i-1 in fresh for i in tg]);base=q>p;y=y.astype(bool);coverage=np.zeros(len(y),bool)
pats={"constant":lambda i:0,"slope":lambda i:fresh[i][0],"area":lambda i:fresh[i][1],"unit":lambda i:fresh[i][2],"lag":lambda i:fresh[i-1][1]}
def fit(keys,lab,train):
    vals={}
    for i in np.flatnonzero(train):
        k=keys[i];s,n=vals.get(k,(0.,0));vals[k]=(s+lab[i]-q[i],n+1)
    return {k:s/(n+24) for k,(s,n) in vals.items() if n>=12}
arms={k:q.copy() for k in ("TWIN",*pats)}
diag={}
for Y in range(2018,2022):
    beg=dt(f"{Y}-01-01");end=dt(f"{Y+1}-01-01")
    train=mask&(o>=dt("2017-01-01"))&(t<beg-7*D)
    ev=mask&(o>=beg)&(o<end)
    assert len(set(tg[train])&set(tg[ev]))==0 and train.sum()>150
    coverage|=ev; yp=y.copy();yp[ev]=~yp[ev]
    diag[Y]=dict(train=int(train.sum()),ev=int(ev.sum()),cells={})
    for k,f in pats.items():
        keys=[(bool(b),int(f(i))) if ok else None for b,i,ok in zip(base,tg,mask)]
        w=fit(keys,y,train);assert w==fit(keys,yp,train)
        diag[Y]["cells"][k]=len(w)
        for i in np.flatnonzero(ev):arms[k][i]=np.clip(q[i]+w.get(keys[i],0),0,1)
ev=coverage
m=o.astype("datetime64[s]").astype("datetime64[M]");keys=np.unique(m[ev]);idx=np.searchsorted(keys,m[ev]);yy=y[ev]
draw=np.random.default_rng(20261212).integers(len(keys),size=(2000,len(keys)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def stat(v):
    h=v[ev]>p[ev]
    c=np.stack([np.bincount(idx,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
bba,bboot=stat(q)
res={}
for k,v in arms.items():
    h=v>p;s,boot=stat(v)
    res[k]=dict(ba=s,brier=float(np.mean((v[ev]-yy)**2)),fixed=int(sum(ev&(h==y)&(base!=y))),harmed=int(sum(ev&(h!=y)&(base==y))),
                d95=list(np.quantile(boot-bboot,[.025,.975])),
                full=float((h[y].mean()+(~h[~y]).mean())/2))
print(json.dumps(dict(monitor_n=int(ev.sum()),diag=diag,out=res),sort_keys=True))
