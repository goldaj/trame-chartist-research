import runpy,sys,json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
_,grammar=sys.argv;sys.argv=[grammar]
g=runpy.run_path(grammar);parse=g["parse"];read=g["read"]
tt,xx=read("H1",Path("input"),3600)
x=np.rint(1e4*np.log(xx[:,3]/xx[:,0])).astype(int)
events={k:{t:s for t,s,n in parse(x,tt,k)} for k in ("signed","pool")}
avail={t:int(np.sign(j)) for t,j in zip(tt,x)}
a,pin=tr.hourly(Path("."),54);t,y,p,q=[a[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and t.max()<1640995200 and len(t)==43800
close=dict(zip(tt,xx[:,3]));o=t-3600
assert all(bool(z)==(close[r]>close[r-3600]) for r,z in zip(t,y))
y=y.astype(bool);base=q>p
signals={k:np.array([v.get(i,0) for i in o]) for k,v in events.items()}
signals["lag"]=np.array([events["signed"].get(i-3600,0) if i in avail else 0 for i in o])
signals["lag_body"]=np.where(signals["lag"]!=0,np.array([avail.get(i,0) for i in o]),0)
m=o.astype("datetime64[s]").astype("datetime64[M]")
blocks=np.unique(m);bi=np.searchsorted(blocks,m)
index=np.random.default_rng(20261212).integers(len(blocks),size=(2000,len(blocks)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def summ(v):
    h=v>p
    counts=np.stack([np.bincount(bi,weights=j) for j in (h&y,y,~h&~y,~y)],axis=1)
    return ba(counts.sum(0)), ba(counts[index].sum(axis=1))
bba,bboot=summ(q)
res={"CUT":dict(ba=bba,brier=float(np.mean((q-y)**2)))}
for k,z in signals.items():
    c=z!=0; v=np.where(c,np.clip(p+z*np.maximum(np.abs(q-p),.01),0,1),q)
    h=v>p;s,boot=summ(v)
    oracle=np.where(c,y,base)
    rob=float((oracle[y].mean()+(~oracle[~y]).mean())/2)
    res[k]=dict(ba=s,brier=float(np.mean((v-y)**2)),n=int(c.sum()),fixed=int(sum((h==y)&(base!=y))),harmed=int(sum((h!=y)&(base==y))),
       d95=list(np.quantile(boot-bboot,[.025,.975])),oracle=rob)
print(json.dumps(dict(months=len(blocks),n=len(o),out=res),sort_keys=True))
