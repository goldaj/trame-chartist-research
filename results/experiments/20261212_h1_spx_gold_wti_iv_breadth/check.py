from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import numpy as np,sys,json
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="4b589238fb020d30ea5cd80c706e9a9541b18518d0f7bb6524df7a92148ff22d"
rows=json.loads(raw)
def dt(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
D=86400;H=3600
block={}
for t,*vv in rows:
    a,b=vv[:3],vv[3:]
    up=[z>v for z,v in zip(a,b)]
    u=dt(t)+D
    assert u<dt("2022-01-01")
    block[u//D]=(int(sum(up)>=2),int(up[0]))
assert len(block)==1247
d,pin=tr.hourly(Path("."),54);t,y,p,q=[d[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and t.max()<dt("2022-01-01")
o=t-H;tg=o//D
u,v=read("H1",Path("input"),H);px=dict(zip(u,v[:,3]))
assert all(bool(x)==(px[r]>px[r-H]) for r,x in zip(t,y))
mask=np.array([i in block and i-1 in block for i in tg])
base=q>p;y=y.astype(bool);split=dt("2019-01-01")
train=mask&(o>=dt("2017-01-01"))&(t<dt("2018-12-25"))
ev=mask&(o>=split);assert train.sum()>8000 and ev.sum()>13000
pats={"constant":lambda i:0,"breadth":lambda i:block[i][0],"lag":lambda i:block[i-1][0],"VIX":lambda i:block[i][1]}
def fit(keys,lab):
    vals={}
    for i in np.flatnonzero(train):
        k=keys[i]
        s,n,dy=vals.get(k,(0.,0,set()))
        dy.add(int(tg[i]))
        vals[k]=(s+lab[i]-q[i],n+1,dy)
    w={k:s/(n+240) for k,(s,n,dy) in vals.items() if n>=240 and len(dy)>=10}
    out=q.copy()
    for i in np.flatnonzero(ev):out[i]=np.clip(q[i]+w.get(keys[i],0),0,1)
    return out,len(w)
arms={"CUT":(q,0)}
yp=y.copy();yp[ev]=~yp[ev]
for k,f in pats.items():
    keys=[(bool(b),int(f(i))) if ok else None for b,i,ok in zip(base,tg,mask)]
    arms[k]=fit(keys,y);assert np.array_equal(arms[k][0],fit(keys,yp)[0])
m=o.astype("datetime64[s]").astype("datetime64[M]");keys=np.unique(m[ev]);idx=np.searchsorted(keys,m[ev]);yy=y[ev]
draw=np.random.default_rng(20261212).integers(len(keys),size=(2000,len(keys)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def stat(v):
    h=v[ev]>p[ev]
    c=np.stack([np.bincount(idx,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
bba,bboot=stat(q);_,vboot=stat(arms["VIX"][0])
res={}
for k,(v,n) in arms.items():
    h=v>p;s,boot=stat(v)
    res[k]=dict(ba=s,brier=float(np.mean((v[ev]-yy)**2)),fixed=int(sum(ev&(h==y)&(base!=y))),harmed=int(sum(ev&(h!=y)&(base==y))),
                d95=list(np.quantile(boot-bboot,[.025,.975])),vix95=list(np.quantile(boot-vboot,[.025,.975])),cells=n,
                full=float((h[y].mean()+(~h[~y]).mean())/2))
print(json.dumps(dict(train_n=int(train.sum()),monitor_n=int(ev.sum()),train_days=len(set(tg[train])),monitor_days=len(set(tg[ev])),out=res),sort_keys=True))
