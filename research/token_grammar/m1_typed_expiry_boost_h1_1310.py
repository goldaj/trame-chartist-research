"""H1-1310: gradient boosting on the frozen typed-expiry token."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1310-m1-typed-expiry-boosted-pre"
def fit_capacity(x,y,train,ev,quadratic):
    a=x[train]; mu=a.mean(0); sd=np.maximum(.001,a.std(0))
    u=np.clip((a-mu)/sd,-4,4);v=np.clip((x[ev]-mu)/sd,-4,4)
    if quadratic:
        i,j=np.triu_indices(u.shape[1])
        u=np.c_[u,u[:,i]*u[:,j]];v=np.c_[v,v[:,i]*v[:,j]]
    m=u.mean(0);std=np.maximum(.001,u.std(0))
    u=(u-m)/std;v=(v-m)/std
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-y[train].mean())/len(u))
    return v@f
def xor_check():
    a=np.tile(np.array([[1.,1.],[1.,-1.],[-1.,1.],[-1.,-1.]]),(8,1))
    y=np.prod(a,axis=1)>0; trn=np.arange(len(a))<16; ev=np.arange(16,len(a))
    assert np.max(np.abs(fit_capacity(a,y,trn,ev,False)))<1e-10
    assert np.array_equal(fit_capacity(a,y,trn,ev,True)>0,y[ev])
from functools import lru_cache
from research.trame_parallel.gram_typed_freshness_assignment import compare
@lru_cache(maxsize=60000)
def lookup(z):
    k,l,r=compare(z)
    assert sum(l)==sum(r)
    return k,l[0]-r[0],sum(l)
def features(x,h,K=60):
    r=x.reshape(-1,12,K//4); vol=h.reshape(-1,12,K//4)
    num=r.sum(2); vv=vol.sum(2)
    flow=np.divide((np.sign(r)*vol).sum(2),vv,out=np.zeros_like(vv),where=vv>0)
    sg=lambda z,e:np.where(abs(z)>e,np.sign(z),0).astype("i1")
    a,b=sg(num,.001),sg(flow,.15)
    def get(u,v):
        z=np.asarray([lookup(tuple(zip(map(int,p),map(int,q),strict=True))) for p,q in zip(u,v,strict=True)]).reshape(-1,3)
        return np.c_[z[:,0]>0,z[:,0]/12,z[:,1:]]
    p=get(a,b); lag=np.c_[np.zeros(len(b),dtype="i1"),b[:,:-1]]
    ctx=np.c_[np.mean(a<0,1),np.mean(a>0,1),np.mean(b<0,1),np.mean(b>0,1),
        num.sum(1)/(np.abs(r).sum((1,2))+1e-12)]
    return dict(front=np.c_[ctx,p],duration=np.c_[ctx,p[:,:2]],lag=np.c_[ctx,get(a,lag)],histogram=ctx)
def check():
    assert lookup(((1,1),(-1,0),(0,0)))==(3,-1,1)
    assert lookup(((1,1),(-1,-1),(0,0)))==(0,0,0)
    assert lookup(((-1,-1),(1,0),(0,0)))==(3,1,-1)

def boosted(z,y,train,ev,n):
    from sklearn.ensemble import HistGradientBoostingClassifier
    M=HistGradientBoostingClassifier(max_iter=n,max_leaf_nodes=4,max_bins=32,min_samples_leaf=64,
        l2_regularization=.3,learning_rate=.05,early_stopping=False,random_state=4417)
    M.fit(z[train],y[train])
    return M.predict_proba(z[ev])[:,1]-y[train].mean()

def run(out):
    check();xor_check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int));ts=ht[ht>=stamp("2012-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    parts={};mask=[]
    for j in range(0,len(ts),512):
        want=(ts[j:j+512]-3*tr.H1)[:,None]-60*np.arange(180,-1,-1)
        ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        closes=mx[ix,3]; vol=mx[ix[:,1:],4]
        keep=(mt[ix]==want).all(axis=1)&(closes>0).all(axis=1)&np.isfinite(closes).all(axis=1)&(vol>=0).all(axis=1)&np.isfinite(vol).all(axis=1)&(np.where(np.isfinite(vol),vol,0).reshape(-1,3,60).sum(axis=2)>0).all(axis=1)
        x=np.diff(np.log(np.where(keep[:,None],closes,1)),axis=1)
        h=np.where(keep[:,None],vol,0)
        m=features(x,h)
        for k,z in m.items():parts.setdefault(k,[]).append(z)
        mask.append(keep)
    arms={k:np.concatenate(v) for k,v in parts.items()};ok=np.concatenate(mask)&oo
    emb=stamp("2017-01-01")-20*tr.H1
    early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    mon=ok[ii];count={}; pp={"base":q.copy()};active=ok&(arms["front"][:,-4]>0)
    for k in ("front","duration","histogram"):
        z=arms[k]
        for name,train in (("long",long),("short",short)):
            for n in ((32,96) if k=="front" else (96,)):
                delta=boosted(z,yy,train,ii[mon],n)
                pr=q.copy();pr[mon]=np.clip(q[mon]+.5*delta,0,1);pp[f"{k}_{n}_{name}"]=pr
    lin=q.copy();lin[mon]=np.clip(q[mon]+.5*fit_capacity(arms["front"],yy,long,ii[mon],False),0,1)
    pp["linear_long"]=lin
    pp["cross"]=pp.pop("front_96_long")
    count={"front":[int(((arms["front"][:,-4]>0)&mask).sum()) for mask in (early,long,short)]+[int(active[ii].sum())]}
    j=dict(protocol=PROTOCOL,sklearn=sklearn.__version__,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(mon.sum()),closures=int(active[ii].sum()),counts=count,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),matched=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=mon,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
