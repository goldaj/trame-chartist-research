from datetime import datetime,timezone
import csv,gzip,hashlib,sys,json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PINS={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def stamps(a,prev):
    vr=prev[:,4].sum()/2;rg=np.log(prev[:,1].max()/prev[:,2].min())/2
    if vr<=0 or rg<=0:return None
    h,l=np.maximum.accumulate(a[:,1]),np.minimum.accumulate(a[:,2])
    v=np.flatnonzero(np.cumsum(a[:,4])>=vr);r=np.flatnonzero(np.log(h/l)>=rg)
    return int(v[0]) if len(v) else 60,int(r[0]) if len(r) else 60
pr=np.array([[10,12,8,10.,4],[10,12,8,10.,4]])
ff=np.array([[10,10,10,10.,8],[10,12,8,10.,0]])
assert stamps(ff,pr)==(0,1) and stamps(ff[::-1],pr)==(1,0) and stamps(ff[:1],pr)==(0,60)
tape={}
for year,sha in PINS.items():
    p=Path(f"input/BTCUSD_bitstamp_1min_{year}.csv.gz")
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    with gzip.open(p,"rt",newline="") as f:
        r=csv.reader(f);assert next(r)[:6]==["datetime_utc","open","high","low","close","volume"]
        cur=[]
        for z in r:
            assert z[0]<"2022" and z[0].endswith("+00:00")
            s=int(datetime.fromisoformat(z[0]).timestamp())
            if s%3600==0:cur=[]
            if s%3600==len(cur)*60:cur.append(list(map(float,z[1:6])))
            if len(cur)==60 and s%3600==3540:tape[s+60]=np.array(cur)
m={}
for s,a in tape.items():
    if s-3600 not in tape:continue
    z=stamps(a,tape[s-3600])
    if z is None:continue
    v,r=z
    hit=int(v<60)+2*int(r<60)
    order=int(v<r)-int(v>r) if hit==3 else 0
    m[s]=(hit,order)
d,pin=tr.hourly(Path("."),54);t,y,p,q=[d[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and t.max()<1640995200
o=t-3600; y=y.astype(bool);base=q>p
split=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
ok=np.array([i in m and j in tape for i,j in zip(o,t)])
assert all(bool(y[i])==(tape[t[i]][-1,3]>tape[o[i]][-1,3]) for i in np.flatnonzero(ok))
train=ok&(t<split-7*86400);ev=ok&(o>=split)
arms={"CUT":q};yp=y.copy();yp[ev]=~yp[ev]
def fit(keys,lab):
    c={}
    for i in np.flatnonzero(train):
        k=keys[i];s,n=c.get(k,(0.,0));c[k]=(s+lab[i]-q[i],n+1)
    w={k:s/(n+240) for k,(s,n) in c.items() if n>=240}
    v=q.copy()
    for i in np.flatnonzero(ev):v[i]=np.clip(q[i]+w.get(keys[i],0),0,1)
    return v
for k,f in (("constant",lambda x:()),("hit",lambda x:x[:1]),("race",lambda x:x)):
    keys=[(bool(b),)+f(m.get(i,(0,0))) for b,i in zip(base,o)]
    arms[k]=fit(keys,y);assert np.array_equal(arms[k],fit(keys,yp))
mon=o[ev].astype("datetime64[s]").astype("datetime64[M]");keys=np.unique(mon);idx=np.searchsorted(keys,mon);yy=y[ev];pv=p[ev]
draw=np.random.default_rng(20261212).integers(len(keys),size=(2000,len(keys)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def stat(v):
    h=v[ev]>pv;c=np.stack([np.bincount(idx,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
bba,bboot=stat(q);hba,hboot=stat(arms["hit"])
out={}
for k,v in arms.items():
    s,boot=stat(v);h=v>p
    out[k]=dict(ba=s,brier=float(np.mean((v[ev]-yy)**2)),fixed=int(sum((h==y)&(base!=y))),harmed=int(sum((h!=y)&(base==y))),
       d95=list(np.quantile(boot-bboot,[.025,.975])),hit95=list(np.quantile(boot-hboot,[.025,.975])),full=float((h[y].mean()+(~h[~y]).mean())/2))
pairs=np.array([m[i] for i in o[ev]])
exact_changed=int(sum((arms["hit"]>p)!=(arms["race"]>p))); latest_prob_diff=int(sum(arms["hit"]!=arms["race"]))
print(json.dumps(dict(train=int(train.sum()),monitor=int(ev.sum()),directions_changed=exact_changed,probabilities_changed=latest_prob_diff,both=int(sum(pairs[:,0]==3)),ties=int(sum((pairs[:,0]==3)&(pairs[:,1]==0))),out=out),sort_keys=True))
