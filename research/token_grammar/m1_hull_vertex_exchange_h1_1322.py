"""H1-1322: first rescue of a prior vertex by forgetting the left anchor."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn

from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1322-hull-vertex-exchange-m1-causal"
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
def envelope(x,a,b,side):
    H=[]
    for i in range(a,b+1):
        while len(H)>1:
            j,k=H[-2:]
            cross=(k-j)*(x[i]-x[j])-(i-j)*(x[k]-x[j])
            if side*cross>1e-10:break
            H.pop()
        H.append(i)
    return H
def event(x,k,removed):
    # Check the immediately preceding packet, never the guaranteed endpoint.
    return tuple(int(k-1 in envelope(x,removed,k,s))-int(k-1 in envelope(x,0,k,s)) for s in (-1,1))
def word(r,removed,fixed=False):
    x=np.r_[0,np.cumsum(r)]
    for k in ((6,) if fixed else range(4,len(r)+1)):
        high,low=event(x[:k+1]/max(1e-12,float(np.max(np.abs(r[:k])))),k,removed)
        assert high>=0 and low>=0
        if high!=low:return (1,k/12,high-low)
    return (0,0,0)
def encode_certificate(r,removed,fixed=False):
    x=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    f=np.zeros((len(r),3))
    for k in ((6,) if fixed else range(4,r.shape[1]+1)):
        q=x[:,:k+1]/np.maximum(1e-12,np.max(np.abs(r[:,:k]),axis=1))[:,None]
        j=np.arange(k-1)
        err=q[:,j]-(q[:,k-1,None]+(j-k+1)*(q[:,k,None]-q[:,k-1,None]))
        hi=(err[:,removed:]<-1e-10).all(1)&(err[:,:removed]>=-1e-10).any(1)
        lo=(err[:,removed:]>1e-10).all(1)&(err[:,:removed]<=1e-10).any(1)
        z=(f[:,0]==0)&(hi!=lo)
        f[z,0]=1;f[z,1]=k/12;f[z,2]=hi[z].astype(int)-lo[z].astype(int)
    return f
def features(x,h,K=60):
    r=x.reshape(-1,12,K//4).sum(2)
    ctx=np.c_[np.mean(r>0,1),np.mean(r==0,1),r.sum(1)/(np.abs(r).sum(1)+1e-12)]
    a=encode_certificate(r,1)
    alt=encode_certificate(r,2)
    fixed=encode_certificate(r,1,True)
    sel=np.arange(0,len(r),32)
    assert np.array_equal(a[sel],np.array([word(u,1) for u in r[sel]]))
    assert np.array_equal(alt[sel],np.array([word(u,2) for u in r[sel]]))
    assert np.array_equal(fixed[sel],np.array([word(u,1,True) for u in r[sel]]))
    return dict(front=np.c_[ctx,a],duration=np.c_[ctx,a[:,:2]],two_anchors=np.c_[ctx,alt],fixed=np.c_[ctx,fixed],histogram=ctx)
def check():
    from itertools import product
    count=0
    for tup in product((-2,-1,1,2),repeat=5):
        r=np.array(tup,float);a=word(r,1)
        assert a==word(3*r+1,1)
        b=word(-r,1)
        assert a[:2]==b[:2] and a[2]==-b[2]
        if a[0]:
            count+=1
            q=int(round(a[1]*12));assert word(r[:q],1)==a
    assert 0<count<4**5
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
