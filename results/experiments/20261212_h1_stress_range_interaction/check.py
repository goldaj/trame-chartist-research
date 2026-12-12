import runpy,sys,json
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
_,pilot,source=sys.argv;sys.argv=[pilot,source];a=runpy.run_path(pilot)
q,p,y,o,tg,block,train0,ev0=[a[k] for k in ("q","p","y","o","tg","block","train","ev")]
tt,xx=read("H1",Path("input"),3600)
logs=np.log(xx[:,1]/xx[:,2]); pos={t:i for i,t in enumerate(tt)};rat=np.full(len(o),np.nan)
for j,t in enumerate(o):
    i=pos.get(t,-1)
    if i>=24 and tt[i]-tt[i-24]==86400:
        med=np.median(logs[i-24:i])
        if med>0:rat[j]=logs[i]/med
ok=np.isfinite(rat);train=train0&ok;ev=ev0&ok
thr=np.quantile(rat[train],.75)
amp=(rat>thr).astype(float);bc=(q>p).astype(float);inter=amp*bc
fresh=np.array([block.get(i,(0,0))[0] for i in tg]);lag=np.array([block.get(i-1,(0,0))[0] for i in tg])
g0=np.stack([np.ones(len(o)),bc,amp,inter],axis=1)
g1=np.c_[g0,fresh,bc*fresh]
g2=np.c_[g1,amp*fresh,inter*fresh]
g3=np.c_[g0,lag,bc*lag,amp*lag,inter*lag]
def fit(H,lab):
    z=H[train];w=z.T@z;reg=np.eye(w.shape[0])*len(z)*.01;reg[0,0]=0
    b=np.linalg.solve(w+reg,z.T@(lab[train]-q[train]))
    r=q.copy()
    r[ev]=np.clip(q[ev]+H[ev]@b,0,1)
    return r
yp=y.copy();yp[ev]=~yp[ev]
arms={"CUT":q}
for k,x in (("local",g0),("additive",g1),("interaction",g2),("lag",g3)):
    v=fit(x,y);assert np.array_equal(v,fit(x,yp));arms[k]=v
m=o.astype("datetime64[s]").astype("datetime64[M]");keys=np.unique(m[ev]);idx=np.searchsorted(keys,m[ev]);yy=y[ev]
draw=np.random.default_rng(20261212).integers(len(keys),size=(2000,len(keys)))
def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
def stat(v):
    h=v[ev]>p[ev]
    c=np.stack([np.bincount(idx,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    return ba(c.sum(0)), ba(c[draw].sum(axis=1))
bba,bboot=stat(q);_,aboot=stat(arms["additive"])
res={};base=q>p
for k,v in arms.items():
    h=v>p;s,boot=stat(v)
    res[k]=dict(ba=s,brier=float(np.mean((v[ev]-yy)**2)),fixed=int(sum(ev&(h==y)&(base!=y))),harmed=int(sum(ev&(h!=y)&(base==y))),
                d95=list(np.quantile(boot-bboot,[.025,.975])),a95=list(np.quantile(boot-aboot,[.025,.975])))
print(json.dumps(dict(train_n=int(train.sum()),monitor_n=int(ev.sum()),thresh=float(thr),out=res),sort_keys=True))
