"""D1-1025: crossing in signed concentration."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1025-lorenz-cross-topology-pre"
from itertools import product
W=8
C=24
def shape(p,n):
    h=n//2
    pos=np.sort(np.where(p>0,p,0),axis=1)[:,-h:]
    neg=np.sort(np.where(p<0,-p,0),axis=1)[:,-h:]
    A=pos.sum(1);B=neg.sum(1)
    d=np.cumsum(pos,axis=1)[:,:-1]*B[:,None]-np.cumsum(neg,axis=1)[:,:-1]*A[:,None]
    balance=((p>0).sum(1)==h)&((p<0).sum(1)==h)
    close=balance&(d.min(1)<0)&(d.max(1)>0)
    span=(d.max(1)-d.min(1))/np.maximum(A*B,1)
    orientation=np.sign(d[np.arange(len(d)),(d!=0).argmax(1)])
    rank=np.where(close,(d*orientation[:,None]<0).argmax(1)+1,0)
    twice=np.zeros(len(d),bool) if h!=4 else (d[:,0]*d[:,1]<0)&(d[:,1]*d[:,2]<0)
    return balance,close,(A-B)/np.maximum(A+B,1),orientation,span,rank,np.where(close,1+twice,0)
def cuts(w):
    k,bal,crossall=np.zeros((3,len(w)),int);m,o,s,r,fq=np.zeros((5,len(w)))
    for n in (4,6,8):
        b,f,u,v,z,a,j=shape(w[:,:n],n)
        take=f&(k==0)
        k[take]=n;m[take]=u[take];o[take]=v[take];s[take]=z[take];r[take]=a[take];fq[take]=j[take]
        bal[b&(bal==0)]=n;crossall[f]=n
    return k,m,o,s,bal,crossall,r,fq
def check():
    for h,expect in [(2,0),(3,900),(4,25056)]:
        a=np.array(list(product(range(1,5),repeat=h)))
        p=np.c_[np.repeat(a,len(a),axis=0),-np.tile(a,(len(a),1))]
        _,f,_,_,_,rank,n=shape(p,2*h)
        assert f.sum()==expect
        if h==4:
            np.testing.assert_equal(np.bincount(rank[f]),[0,0,15696,9360])
            assert (n==2).sum()==2016
    assert shape(np.array([[1,1,2,-1,-2,-2]]),6)[1][0]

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
        q=np.quantile(np.abs(z[:,:C]),[.25,.5,.75],axis=1).T
        a=z[:,C:];b=z[:,C-1:-1]
        return np.sign(a).astype(int)*(1+(np.abs(a[:,:,None])>q[:,None,:]).sum(2)),np.sign(b).astype(int)*(1+(np.abs(b[:,:,None])>q[:,None,:]).sum(2))
    a,x=fields(r);b,y=fields(wick)
    k,m,o,s,d,f,j,p=cuts(a);l,lm,lo,ls,_,_,lj,lp=cuts(x);wk,wm,wo,ws,_,_,wj,wp=cuts(b)
    context=np.c_[np.ones(len(a)),a.mean(1)/4,b.mean(1)/4,np.mean(a>0,axis=1),np.mean(b>0,axis=1),np.mean(np.sign(a)!=np.sign(b),axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,m,o,s,j=0,p=0):
        return np.c_[t/W,m,o,s,np.broadcast_to(j,t.shape)/3,np.broadcast_to(p,t.shape)/2]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,m,o,s,j,p),noshape=token(k,m,o,s),rank_only=token(k,m,o,s,j),count_only=token(k,m,o,s,zero,p),mass=token(k,m,zero,zero),lag=token(l,lm,lo,ls,lj,lp),matched=token(k,np.where(va,lm,0),np.where(va,lo,0),np.where(va,ls,0),np.where(va,lj,0),np.where(va,lp,0)),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),balanced=token(d,zero,zero,zero),last=token(f,zero,zero,zero),wick=token(wk,wm,wo,ws,wj,wp)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-6]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-6]*W).astype(int)).tolist(),rank_hist=np.bincount(np.rint(mat["front"][ii,-2]*3).astype(int)).tolist(),flip_hist=np.bincount(np.rint(mat["front"][ii,-1]*2).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))







