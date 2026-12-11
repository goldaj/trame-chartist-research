"""H1-1321: first agreement of two unique bivariate median positions."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn

from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1321-bivariate median-seal-causal"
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
def encode(r,v,rule):
    n=len(r); first=np.zeros(n,int); med=np.zeros(n); changed=np.zeros(n,bool)
    row=np.arange(n)
    for k in range(3,min(12,r.shape[1]+1),2):
        a,b=r[:,:k],v[:,:k]
        if rule=="rotate":b=np.roll(b,1,axis=1)
        if rule=="price":b=np.abs(a)
        pos=k//2
        j=np.argsort(a,axis=1,kind="stable")[:,pos];l=np.argsort(b,axis=1,kind="stable")[:,pos]
        ra=a[row,j];vb=b[row,l]
        unique=((a==ra[:,None]).sum(1)==1)&((b==vb[:,None]).sum(1)==1)
        agree=(j==l)&unique
        use=(first==0)&changed&agree&(k>=5)
        first[use]=k;med[use]=np.sign(ra[use])
        changed=unique&~agree
    return np.c_[first>0,first/12,med]
def features(x,h,K=60):
    r=x.reshape(-1,12,K//4).sum(2);v=h.reshape(-1,12,K//4).sum(2)
    ctx=np.c_[np.mean(r>0,1),np.mean(r==0,1),r.sum(1)/(np.abs(r).sum(1)+1e-12)]
    a=encode(r,v,"true")
    return dict(front=np.c_[ctx,a],duration=np.c_[ctx,a[:,:2]],price=np.c_[ctx,encode(r,v,"price")],rotate=np.c_[ctx,encode(r,v,"rotate")],histogram=ctx)
def check():
    from itertools import permutations
    v=np.array(list(permutations(range(5))))
    n=len(v); r=np.tile(np.arange(5),(n,1))
    out=encode(r,v,"true")
    for j,u in enumerate(v):
        old=sorted(range(3),key=lambda i:u[i])[1]
        now=sorted(range(5),key=lambda i:u[i])[2]
        assert bool(out[j,0])==(old!=1 and now==2)
    rr=np.tile(np.r_[np.arange(5),np.arange(5,12)],(n,1))
    vv=np.c_[v,np.repeat(np.arange(5,12)[None,:],n,axis=0)]
    full=encode(rr,vv,"true")
    assert np.array_equal(full[out[:,0]==1],out[out[:,0]==1])
    assert np.array_equal(encode(rr,1+7*vv,"true"),full)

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
    mon=ok[ii];count={}; pp={"base":q.copy()};active=ok&(arms["front"][:,-3]>0)
    for k,z in arms.items():
        for name,train in (("long",long),("short",short)):
            delta=fit_capacity(z,yy,train,ii[mon],False)
            pr=q.copy();pr[mon]=np.clip(q[mon]+.5*delta,0,1)
            pp[f"{k}_{name}"]=pr
    pp["cross"]=pp.pop("front_long")
    count={"front":[int(((arms["front"][:,-3]>0)&mask).sum()) for mask in (early,long,short)]+[int(active[ii].sum())]}
    j=dict(protocol=PROTOCOL,sklearn=sklearn.__version__,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(mon.sum()),closures=int(active[ii].sum()),counts=count,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),matched=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=mon,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
