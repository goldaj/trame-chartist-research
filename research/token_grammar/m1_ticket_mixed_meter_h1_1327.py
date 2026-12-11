"""H1-1327: matching ambiguity using mixed allowable lags 1, 2 and 4."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn

from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1327-mixed-meter-ticket-ambiguity"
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
def match(s,v,k,mode):
    a=[i for i in range(k) if s[i]>0];b=[i for i in range(k) if s[i]<0]
    if len(a)!=len(b):return -1
    edges=[[j for j,z in enumerate(b) if abs(z-i) in (1,2,4) and (mode=="plain" or ((v[i]==v[z])==(mode=="typed")))] for i in a]
    counts={0:1}
    for l in edges:
        new={}
        for mask,n in counts.items():
            for j in l:
                bit=1<<j
                if not mask&bit:
                    k2=mask|bit;new[k2]=min(3,n+new.get(k2,0))
        counts=new
        if not counts:break
    return counts.get((1<<len(b))-1,0)
def cut(s,v,mode,kind):
    previous=0
    for k in range(4,len(s)+1,2):
        n=match(s,v,k,mode)
        if n<0:continue
        if n==1 and (previous>=2 or kind=="existence"):return (1,k/12,s[k-1])
        previous=n
    return (0,0,0)
def features(x,h,K=60):
    r=x.reshape(-1,12,K//4).sum(2);vv=h.reshape(-1,12,K//4).sum(2)
    s=np.where(r>0,1,-1);v=np.c_[np.zeros(len(s),int),vv[:,1:]>vv[:,:-1]].astype(int)
    hist=np.c_[np.mean(r>0,1),np.mean(r==0,1),r.sum(1)/(np.abs(r).sum(1)+1e-12)]
    arr=np.array([cut(w,u,"typed","demote") for w,u in zip(s,v)])
    plain=np.array([cut(w,u,"plain","demote") for w,u in zip(s,v)])
    exists=np.array([cut(w,u,"typed","existence") for w,u in zip(s,v)])
    return dict(front=np.c_[hist,arr],duration=np.c_[hist,arr[:,:2]],plain=np.c_[hist,plain],first_unique=np.c_[hist,exists],histogram=hist)
def check():
    w,u=np.divmod(np.array([0,2,2,0,0,1,3,2]),2);w=2*w-1
    assert match(w,u,4,"typed")==2 and match(w,u,8,"typed")==1
    assert cut(w,u,"typed","demote")== (1,8/12,1)
    assert cut(-w,u,"typed","demote")== (1,8/12,-1)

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
    if int((active&long).sum())<40:
        out.mkdir(parents=True,exist_ok=True)
        j=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
          h1_sha256=tr.SOURCE,reference_sha256=base,minute_pins=pins,fit=False,train_closures=int((active&long).sum()),
          monitor_closures=int(active[ii].sum()),monitor_n=len(t),min_train_closures=40)
        (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
        return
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
