"""H1-1309: first nested typed closure of price and signed-volume state changes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1309-m1-nested-typed-transitions-pre"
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
def cut(z,typed):
    q=[];deep=False;outer=0
    for i,x in enumerate(z):
        if not x:continue
        k=abs(x)
        if x>0:
            if k in q:q=[];deep=False
            if not q:outer=k
            q.append(k)
            deep|=len(q)==2
        elif not q or typed and q[-1]!=k:q=[];deep=False
        else:
            q.pop()
            if not q and deep:return i+1,outer
    return 0,0
@lru_cache(maxsize=60000)
def lookup(z):
    return (*cut(z,True),*cut(z,False))
def features(x,h,K=60):
    r=x.reshape(-1,12,K//4); vol=h.reshape(-1,12,K//4)
    num=r.sum(2);vv=vol.sum(2)
    flow=np.divide((np.sign(r)*vol).sum(2),vv,out=np.zeros_like(vv),where=vv>0)
    sg=lambda z,e:np.where(abs(z)>e,np.sign(z),0).astype("i1")
    a,b=sg(num,.001),sg(flow,.15)
    A=np.c_[np.zeros(len(a),dtype="i1"),np.diff(a)];B=np.c_[np.zeros(len(b),dtype="i1"),np.diff(b)]
    signals=np.where((A!=0)&(B==0),np.sign(A),np.where((A==0)&(B!=0),2*np.sign(B),0))
    z=np.asarray([lookup(tuple(map(int,row))) for row in signals]).reshape(-1,4)
    def pack(a):return np.c_[a[:,0]>0,a[:,0]/12,np.where(a[:,0]>0,2*a[:,1]-3,0),np.zeros(len(a))]
    p=pack(z[:,:2]);q=pack(z[:,2:])
    ctx=np.c_[np.mean(a<0,1),np.mean(a>0,1),np.mean(b<0,1),np.mean(b>0,1),
        num.sum(1)/(np.abs(r).sum((1,2))+1e-12)]
    return dict(front=np.c_[ctx,p],duration=np.c_[ctx,p[:,:2]],no_type_check=np.c_[ctx,q],histogram=ctx)
def check():
    from itertools import product
    assert lookup((1,2,-2,-1))==(4,1,4,1)
    assert lookup((1,2,-1,-2))==(0,0,4,1)
    w=list(product((1,2,-1,-2),repeat=8))
    assert sum(cut(v,True)[0]>0 for v in w)==2198
    assert sum(cut(v,False)[0]>0 for v in w)==9048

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
    for k,z in arms.items():
        for name,train in (("long",long),("short",short)):
            delta=fit_capacity(z,yy,train,ii[mon],False)
            pr=q.copy();pr[mon]=np.clip(q[mon]+.5*delta,0,1)
            pp[f"{k}_{name}"]=pr
    pp["cross"]=pp.pop("front_long")
    count={"front":[int(((arms["front"][:,-4]>0)&mask).sum()) for mask in (early,long,short)]+[int(active[ii].sum())]}
    j=dict(protocol=PROTOCOL,sklearn=sklearn.__version__,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(mon.sum()),closures=int(active[ii].sum()),counts=count,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),matched=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=mon,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
