"""H1-1325: matched 32/128 RBF random features on frozen H1-1324 grammar."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn

from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1325-joint-split-phrase-kernel-minute"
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
def fit_kernel(x,y,train,ev,width):
    a=x[train]; mu=a.mean(0);sd=np.maximum(.001,a.std(0))
    u=np.clip((a-mu)/sd,-4,4);v=np.clip((x[ev]-mu)/sd,-4,4)
    gen=np.random.default_rng(20261211)
    J=gen.normal(size=(128,u.shape[1]))[:width].T/(u.shape[1]**.5)
    b=gen.uniform(0,2*np.pi,size=128)[:width]
    a=np.sqrt(2/width)*np.cos(u@J+b);z=np.sqrt(2/width)*np.cos(v@J+b)
    m=a.mean(0);a=a-m;z=z-m
    f=np.linalg.solve(a.T@a/len(a)+.1*np.eye(width),a.T@(y[train]-y[train].mean())/len(a))
    return z@f
def xor_check():
    a=np.tile(np.array([[1.,1.],[1.,-1.],[-1.,1.],[-1.,-1.]]),(8,1))
    y=np.prod(a,axis=1)>0; trn=np.arange(len(a))<16; ev=np.arange(16,len(a))
    assert np.max(np.abs(fit_capacity(a,y,trn,ev,False)))<1e-10
    assert np.array_equal(fit_capacity(a,y,trn,ev,True)>0,y[ev])
def words(trace):
    book=set();buf=();out=[]
    for k in trace:
        buf=(*buf,int(k))
        close=buf not in book
        out.append(close)
        if close:book.add(buf);buf=()
    return np.array(out,bool)
def decide(s,v):
    a,b,u=words(s),words(v),words(2*s+v)
    only_u=u&~a&~b
    only_ab=a&b&~u
    direct=0; streak=None
    for j in range(len(s)):
        if only_u[j] or only_ab[j]:
            k=1 if only_u[j] else -1
            if streak is not None and k==-streak:
                return (1,(j+1)/len(s),k)
            streak=k
    return (0,0,0)
def words_batch(trace,B):
    book=np.zeros(trace.shape,np.int64);buf=np.zeros(len(trace),np.int64);out=np.empty(trace.shape,bool)
    for i in range(trace.shape[1]):
        buf=B*buf+trace[:,i]+1
        close=~(book[:,:i]==buf[:,None]).any(1)
        out[:,i]=close
        book[close,i]=buf[close]
        buf[close]=0
    return out
def decide_batch(s,v):
    a,b,u=words_batch(s,3),words_batch(v,3),words_batch(2*s+v,5)
    keys=(u&~a&~b).astype(int)-(a&b&~u).astype(int)
    out=np.zeros((len(s),3)); last=np.zeros(len(s),int)
    for j in range(s.shape[1]):
        q=keys[:,j];use=(out[:,0]==0)&(q!=0)&(last==-q)
        out[use]=np.c_[np.ones(use.sum()),np.full(use.sum(),(j+1)/s.shape[1]),q[use]]
        last=np.where(q!=0,q,last)
    return out
def features(x,h):
    r=x.reshape(-1,24,8).sum(2);vv=h.reshape(-1,24,8).sum(2)
    s=(r>0).astype(int);v=np.c_[np.zeros(len(s),int),vv[:,1:]>vv[:,:-1]].astype(int)
    hist=np.c_[np.mean(r>0,1),np.mean(r==0,1),r.sum(1)/(np.abs(r).sum(1)+1e-12)]
    arr=decide_batch(s,v)
    lag=np.c_[np.zeros(len(s),int),v[:,:-1]]
    late=decide_batch(s,lag)
    j=np.arange(0,len(s),32)
    assert np.array_equal(arr[j],np.array([decide(a,b) for a,b in zip(s[j],v[j])]))
    assert np.array_equal(late[j],np.array([decide(a,b) for a,b in zip(s[j],lag[j])]))
    assert not decide_batch(s[j],s[j]).any()
    return dict(front=np.c_[hist,arr],duration=np.c_[hist,arr[:,:2]],lag=np.c_[hist,late],histogram=hist)
def check():
    from itertools import product
    count=0
    for z in product(range(4),repeat=7):
        a,b=np.divmod(np.array(z),2);u=decide(a,b)
        assert decide(a,a)==(0,0,0)
        if u[0]:
            count+=1
            k=round(u[1]*len(a)); shorter=decide(a[:k],b[:k])
            assert shorter==(1,1,u[2])
    assert count>0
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
        want=(ts[j:j+512]-3*tr.H1)[:,None]-60*np.arange(192,-1,-1)
        ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        closes=mx[ix,3]; vol=mx[ix[:,1:],4]
        keep=(mt[ix]==want).all(axis=1)&(closes>0).all(axis=1)&np.isfinite(closes).all(axis=1)&(vol>=0).all(axis=1)&np.isfinite(vol).all(axis=1)&(np.where(np.isfinite(vol),vol,0).reshape(-1,3,64).sum(axis=2)>0).all(axis=1)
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
            for kind in (0,32,128):
                delta=fit_capacity(z,yy,train,ii[mon],False) if kind==0 else fit_kernel(z,yy,train,ii[mon],kind)
                pr=q.copy();pr[mon]=np.clip(q[mon]+.5*delta,0,1)
                pp[f"{k}_{name}_{kind}"]=pr
    pp["cross"]=pp.pop("front_long_32")
    count={"front":[int(((arms["front"][:,-3]>0)&mask).sum()) for mask in (early,long,short)]+[int(active[ii].sum())]}
    j=dict(protocol=PROTOCOL,sklearn=sklearn.__version__,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(mon.sum()),closures=int(active[ii].sum()),counts=count,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),matched=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=mon,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
