from datetime import datetime,timezone
from pathlib import Path
import numpy as np,sys,json,runpy
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
_,grammar,source=sys.argv;sys.argv=[grammar,source];g=runpy.run_path(grammar)
arr,rows,lg=[g[k] for k in ("a","rows","leader")]
D=86400;H=3600
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def state(mode):
    mid=[];close=[];seen=[]
    for i,(chg,connected) in enumerate(arr):
        if not connected:seen=[]
        a=lg(chg)
        if a is None:seen=[]
        elif not seen:seen=[a]
        elif a!=seen[-1]:
            if a in seen or (mode=="strict" and chg[seen[-1]]>=0):
                seen=[a]
            else:
                seen.append(a)
                if len(seen)==3:close.append(i);seen=[a]
        mid.append(len(seen)==2)
    assert close==[t[0] for t in g["runs"][mode]]
    return mid,np.array(close)
sm,closes=state("strict");om,_=state("open")
assert len(closes)==48
block={dt(r[0])+D:(s,o,sum(v>0 for v in x[0])>=2) for r,s,o,x in zip(rows,sm,om,arr)}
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
for k,j in (("constant",None),("strict",0),("open",1),("breadth",2)):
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
