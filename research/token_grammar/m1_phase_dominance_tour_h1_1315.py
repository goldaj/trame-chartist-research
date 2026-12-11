"""H1-1315: first three-way tour of dominant cumulative phases."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1315-m1-phase-dominance-tour-pre"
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
def pack(r):
    a,b,c,d=np.moveaxis(r,2,0)
    P=np.abs(np.stack((a-b-c+d,a-b+c-d,a+b-c-d),2)).cumsum(1)
    w=P.argmax(2); top=P.max(2); unique=((P==top[:,:,None]).sum(2)==1)&(top>1e-12)
    z=np.zeros((len(r),4)); hit2=np.zeros(len(r),bool); dur2=np.zeros(len(r));i=np.arange(len(r))
    for k in (1,2,3):
        changed=unique[:,k]&unique[:,k-1]&(w[:,k]!=w[:,k-1])
        new=changed&~hit2;dur2[new]=(k+1)/4;hit2|=changed
        if k<2:continue
        L,M,N=(w[:,j] for j in (k-2,k-1,k));hit=unique[:,k-2:k+1].all(1)&(L!=M)&(M!=N)&(L!=N)&(z[:,0]==0)
        frac=top[:,k]/np.maximum(P[:,k].sum(1),1e-12)
        cyc=2*((M-L)%3==1)-1
        z[hit]=np.c_[np.ones(len(r)),np.full(len(r),(k+1)/4),cyc,frac][hit]
    return z,np.c_[hit2,dur2],P[:,-1]/np.maximum(P[:,-1].sum(1,keepdims=True),1e-12)
def features(x,h,K=40):
    r=x.reshape(-1,4,4,K//4).sum(3)
    p,u,q=pack(r)
    ctx=np.c_[r.sum(2)/(np.abs(r).sum((1,2))[:,None]+1e-12),np.mean(r.reshape(-1,16)>0,1)]
    return dict(front=np.c_[ctx,p],duration=np.c_[ctx,p[:,:2]],first_switch=np.c_[ctx,u],fixed=np.c_[ctx,q],histogram=ctx)
def check():
    x=np.array([[[1.,-1.,-1.,1.],[2.,-2.,2.,-2.],[3.,3.,-3.,-3.],[0.,0.,0.,0.]]])
    z=pack(x)[0]
    assert z[0,0]==1 and z[0,1]==.75 and z[0,2]==1
    x[:,3,:]=[1,-1,1,-1]
    np.testing.assert_array_equal(z,pack(x)[0])
    np.testing.assert_allclose(z,pack(x*4)[0])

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
        want=(ts[j:j+512]-3*tr.H1)[:,None]-60*np.arange(160,-1,-1)
        ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        closes=mx[ix,3]; vol=mx[ix[:,1:],4]
        keep=(mt[ix]==want).all(axis=1)&(closes>0).all(axis=1)&np.isfinite(closes).all(axis=1)&(vol>=0).all(axis=1)&np.isfinite(vol).all(axis=1)&(np.where(np.isfinite(vol),vol,0).reshape(-1,4,40).sum(axis=2)>0).all(axis=1)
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
