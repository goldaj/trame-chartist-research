"""H1-1303 Nyström landmark ridge, fixed H1-1249 representation."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1303-m1-fixed-grammar-nystrom-pre"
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
def calc(x,h,K=60):
    d=x.reshape(-1,3,K);w=h.reshape(-1,3,K)
    D=d.sum(axis=2);H=w.sum(axis=2);ab=np.abs(d).sum(axis=2).cumsum(axis=1)
    within=(w*(2*np.cumsum(d,axis=2)-d)).sum(axis=2)-D*H
    net=D.cumsum(axis=1);clock=H.cumsum(axis=1)
    coarse=(H*(2*net-D)).cumsum(axis=1)-net*clock
    residual=within.cumsum(axis=1)
    den=np.maximum(ab*clock,1e-12)
    return coarse/den,residual/den
def features(x,h,K=60):
    c,r=calc(x,h,K); a=c+r
    ru=calc(x,np.ones_like(h),K)
    f={}
    def pack(c,r,mode,rev=1):
        a=c+rev*r
        s=lambda v: np.where(np.abs(v)>1e-10,np.sign(v),0)
        cond=s(c)*s(a)<0
        if mode=="local":cond=s(r)*s(a)<0
        if mode=="fixed":cond[:]=False;cond[:,2]=True
        cond[:,0]=False
        hit=cond.any(axis=1);k=cond.argmax(axis=1)
        ix=np.arange(len(c))
        return np.c_[hit,np.where(hit,(k+1)/3,0),np.where(hit,c[ix,k],0),np.where(hit,a[ix,k],0),np.where(hit,rev*r[ix,k],0)]
    f["front"]=pack(c,r,"front");f["duration"]=f["front"].copy();f["duration"][:,2:]=0
    f["reversed"]=pack(c,r,"front",-1)
    f["uniform"]=pack(*ru,"front")
    f["local"]=pack(c,r,"local");f["fixed"]=pack(c,r,"fixed")
    f["coarse"]=np.zeros_like(f["fixed"]);f["coarse"][:,2]=c[:,-1]
    ctx=np.c_[x.reshape(-1,3,K).sum(axis=2)/(np.abs(x).sum(axis=1,keepdims=True)+1e-12),np.log1p(h.reshape(-1,3,K).sum(axis=2))]
    return {k:np.c_[ctx,z] for k,z in f.items()}
def check():
    w=(np.arange(4**9)[:,None]>>np.arange(0,18,2))&3
    x=np.where(w<2,-1.,1.);h=1+2*(w%2)
    a=features(x,h,K=3);assert a["front"][:,-5].sum()==36092
    assert a["uniform"][:,-5].sum()==8192
    xr=x.reshape(-1,3,3)[:,:,::-1].reshape(-1,9)
    hr=h.reshape(-1,3,3)[:,:,::-1].reshape(-1,9)
    np.testing.assert_allclose(a["reversed"],features(xr,hr,K=3)["front"],atol=1e-15)
DIAGNOSTICS=[]
def nonlinear(z,y,train,ev,n):
    from sklearn.mixture import GaussianMixture
    a=z[train]; mu=a.mean(0);sd=np.maximum(.001,a.std(0))
    standard=lambda w:np.clip((w-mu)/sd,-4,4)
    a=standard(a);x=standard(z[ev]);Y=y[train]; prior=Y.mean();p=[]
    for cl in (False,True):
        m=GaussianMixture(n_components=n,covariance_type="diag",reg_covar=.05,max_iter=52,n_init=1,random_state=38716,tol=.001,init_params="kmeans")
        m.fit(a[Y==cl]);p.append(m.score_samples(x))
        DIAGNOSTICS.append(dict(components=n,year_count=len(a),observed_class=int(cl),converged=bool(m.converged_),iterations=int(m.n_iter_)))
    log=np.clip(p[1]-p[0]+np.log(prior/(1-prior)),-7.,7.)
    return 1/(1+np.exp(-log))-prior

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
    mon=ok[ii];count={}; pp={"base":q.copy()};active=ok&(arms["front"][:,-5]>0)
    for k in ("front","duration","coarse"):
        z=arms[k]
        count[k]=[int(((z[:,-5]>0)&mask).sum()) for mask in (early,long,short)]+[int(((z[ii,-5]>0)&mon).sum())]
        lin=q.copy();lin[mon]=np.clip(q[mon]+.5*fit_capacity(z,yy,long,ii[mon],False),0,1);pp["linear_"+k]=lin
        for name,train in (("long",long),("short",short)):
            for landmarks in ((1,4) if k=="front" else (4,)):
                d=nonlinear(z,yy,train,ii[mon],landmarks)
                pr=q.copy();pr[mon]=np.clip(q[mon]+.5*d,0,1)
                pp[f"{k}_{landmarks}_{name}"]=pr
    pp["cross"]=pp.pop("front_4_long")
    j=dict(density_diagnostics=DIAGNOSTICS,protocol=PROTOCOL,sklearn=sklearn.__version__,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(mon.sum()),closures=int(active[ii].sum()),counts=count,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),matched=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=mon,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
