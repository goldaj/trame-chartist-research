"""D1-1029: unsupported cut of a two-mass prefix."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1029-unsupported-mass-gap-pre"
from itertools import product
W=8
C=24
def analyze(a,b):
    ca=np.cumsum(a,axis=1);cb=np.cumsum(b,axis=1)
    x=np.abs(ca[:,-1,None]-2*ca[:,:-1]);y=np.abs(cb[:,-1,None]-2*cb[:,:-1])
    v=x.shape[1];m=len(x)
    nx=np.zeros((m,v),int);dx=np.ones_like(nx)
    ny=np.ones_like(nx);dy=np.ones_like(nx)
    dom=np.zeros((m,v),bool);impossible=dom.copy()
    for j in range(v):
        px=x-x[:,j,None];py=y-y[:,j,None];s=px-py
        dom|=(px>=0)&(py>=0)&((px>0)|(py>0))
        impossible|=(s==0)&(py>0)
        lower=(s<0)&(py*dx>nx*(-s));upper=(s>0)&((-py)*dy<ny*s)
        nx[lower]=py[lower];dx[lower]=-s[lower];ny[upper]=-py[upper];dy[upper]=s[upper]
    supported=~impossible&(nx*dy<=ny*dx)&(ny>0)&(nx<dx)
    uns=(~dom)&(~supported)
    return uns,(~dom).sum(1)
def distance(a,b,idx,norm=True):
    ca=np.cumsum(a,axis=1);cb=np.cumsum(b,axis=1)
    x=np.abs(ca[:,-1,None]-2*ca[:,:-1]);y=np.abs(cb[:,-1,None]-2*cb[:,:-1])
    out=[]
    for X,Y,M in ((x,y,cb[:,-1]),(y,x,ca[:,-1])):
        u=X[np.arange(len(X)),idx];v=Y[np.arange(len(Y)),idx];gap=np.zeros(len(u))
        for i in range(X.shape[1]):
            for j in range(X.shape[1]):
                d=X[:,j]-X[:,i];ok=(X[:,i]<u)&(u<X[:,j])
                h=((v-Y[:,i])*d-(Y[:,j]-Y[:,i])*(u-X[:,i]))/np.where(ok,d,1)
                gap=np.maximum(gap,np.where(ok,h,0))
        out.append(gap/M if norm else gap)
    return out
def cuts(x,y):
    k,p,d,n=np.zeros((4,len(x)),int);g,h=np.zeros((2,len(x)))
    for i in range(4,W+1):
        a,b=analyze(x[:,:i],y[:,:i])
        f=a.any(1);take=f&(k==0)
        k[take]=i;p[take]=b[take];d[take]=a.sum(1)[take];n[take]=a.argmax(1)[take]+1
        g[take],h[take]=distance(x[take,:i],y[take,:i],n[take]-1)
    return k,p,d,n,g,h
def check():
    a=np.array(list(product(range(1,5),repeat=4)))
    l=np.repeat(a,len(a),axis=0);r=np.tile(a,(len(a),1));u,k=analyze(l,r)
    assert u.any(1).sum()==126 and u.sum()==126
    keep=u.any(1);m,n=distance(l[keep],r[keep],u[keep].argmax(1),False)
    for q in (m,n):np.testing.assert_equal(np.bincount(np.rint(q*3).astype(int)),[0,0,54,54,0,0,18])
    assert analyze([[4,2,1,1]],[[1,1,2,4]])[0].tolist()==[[False,True,False]]

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    r=np.log(c/o); wick=np.log(h/np.maximum(o,c))-np.log(np.minimum(o,c)/l)
    def fields(z):
        q=np.quantile(z[:,:C],[.25,.5,.75],axis=1).T
        return 1+(z[:,C:,None]>q[:,None,:]).sum(2),1+(z[:,C-1:-1,None]>q[:,None,:]).sum(2)
    a,x=fields(np.abs(r));b,y=fields(v);c,z=fields(np.abs(wick))
    k,f,d,n,g,h=cuts(a,b);l,lf,ld,ln,lg,lh=cuts(x,y);wk,wf,wd,wn,wg,wh=cuts(c,b)
    context=np.c_[np.ones(len(a)),a.mean(1)/4,b.mean(1)/4,c.mean(1)/4,np.mean(a!=b,axis=1),np.mean(a!=c,axis=1),np.mean(b!=c,axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,d,n,g=0,h=0):
        return np.c_[t/W,p/W,d/W,n/W,np.broadcast_to(g,t.shape),np.broadcast_to(h,t.shape)]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,f,d,n,g,h),nogap=token(k,f,d,n),p_only=token(k,f,d,n,g),v_only=token(k,f,d,n,zero,h),noindex=token(k,f,d,zero),count=token(k,f,zero,zero),lag=token(l,lf,ld,ln,lg,lh),matched=token(k,np.where(va,lf,0),np.where(va,ld,0),np.where(va,ln,0),np.where(va,lg,0),np.where(va,lh,0)),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wf,wd,wn,wg,wh)).items():
        z=np.zeros((len(end),context.shape[1]+6));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-6]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii]; arm_active=has&(z[:,-6]>0); counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()),active_train=int((long&arm_active).sum()),active_short=int((short&arm_active).sum()),active_early=int((early&arm_active).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any() and (name=='histogram' or (train&arm_active).sum()>=40):pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-6]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-6]*W).astype(int)).tolist(),both_gaps=int(((mat["front"][ii,-2]>0)&(mat["front"][ii,-1]>0)).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))








