"""H1-1305: lead-lag handover between price and signed-volume sign changes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1305-m1-signed-volume-handover-pre"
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
def features(x,h,K=60):
    r=x.reshape(-1,12,K//4); vol=h.reshape(-1,12,K//4)
    num=r.sum(2); flow=(vol*np.sign(r)).sum(2)
    a=np.sign(num); b=np.sign(flow)
    ua=np.diff(a,axis=1); ub=np.diff(b,axis=1)
    def parse(p,q):
        hitup=(p[:,1:]>0)&(q[:,:-1]>0)&(q[:,1:]==0)&(p[:,:-1]==0)
        hitdn=(p[:,1:]<0)&(q[:,:-1]<0)&(q[:,1:]==0)&(p[:,:-1]==0)
        uprev=(q[:,1:]>0)&(p[:,:-1]>0)&(p[:,1:]==0)&(q[:,:-1]==0)
        dnrev=(q[:,1:]<0)&(p[:,:-1]<0)&(p[:,1:]==0)&(q[:,:-1]==0)
        sig=hitup.astype(int)-hitdn.astype(int)+2*uprev.astype(int)-2*dnrev.astype(int)
        found=(sig!=0).any(1); ix=(sig!=0).argmax(1)
        val=sig[np.arange(len(sig)),ix]
        return np.c_[found,np.where(found,(ix+3)/12,0),np.sign(val),np.where(found,np.abs(val)==2,0)]
    front=parse(ua,ub)
    placebo=parse(ua,np.c_[np.zeros(len(x)),ub[:,:-1]])
    controls=np.c_[np.mean(a>0,1),np.mean(a<0,1),np.mean(b>0,1),np.mean(b<0,1),
        np.mean(ua!=0,1),np.mean(ub!=0,1),num.sum(1)/(np.abs(r).sum((1,2))+1e-12)]
    return dict(front=np.c_[controls,front],duration=np.c_[controls,front[:,:2]],shuffle=np.c_[controls,placebo],histogram=controls)
def check():
    pos=[.01,.01,-.015,0.]
    x=np.array([[-v for v in pos],[-v for v in pos]]+[pos]*10).reshape(1,-1)
    h=np.tile([1.,1.,1.,1.],12).reshape(1,-1)
    h[:,4:8]=[1,1,7,1]
    z=features(x,h,K=16)["front"][0,-4:]
    assert z.tolist()==[1.,3/12,1.,0.],z
    clone=h.copy();clone[:,12:]*=2
    assert np.array_equal(z,features(x,clone,K=16)["front"][0,-4:])
    assert features(x,np.ones_like(h),K=16)["front"][0,-4]==0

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
