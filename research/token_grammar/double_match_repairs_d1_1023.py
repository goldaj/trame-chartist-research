"""D1-1023: two possible single-edge additions yielding disjoint matchings."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1023-double-match-repairs-pre"
from itertools import permutations
W=14
C=24
def build():
 g=np.arange(65536,dtype=np.int32);edges=(g[:,None]>>np.arange(16))&1;grid=edges.reshape(-1,4,4)
 deg=(grid.sum(1).min(1)>=2)&(grid.sum(2).min(1)>=2)
 ms=[sum(1<<(4*i+j) for i,j in enumerate(p)) for p in permutations(range(4))]
 f=(g[:,None]&ms)==ms;cnt=f.sum(1);crit=np.bitwise_and.reduce(np.where(f,ms,65535),axis=1)
 double=np.zeros(len(g),bool)
 for i,a in enumerate(ms):
    for j in range(i):
       if not a&ms[j]:double|=f[:,i]&f[:,j]
 repairs=sum(((g>>i)&1==0)&double[g|(1<<i)] for i in range(16))
 req=(cnt>0)&~double&(repairs>=2)
 return np.c_[req,deg,double,edges.sum(1),cnt,repairs]
TABLE=build()
def cuts(x,y):
 g=np.zeros(len(x),dtype=np.int32);k=dd=bb=np.zeros(len(x),dtype=int);k=k.copy();dd=dd.copy();bb=bb.copy()
 e=np.zeros(len(x));m=e.copy();r=e.copy()
 for i in range(W):
    g|=(1<<(4*x[:,i]+y[:,i])).astype(np.int32)
    a,d,b,q,n,u=TABLE[g].T
    yes=(k==0)&(a>0)
    k[yes]=i+1;e[yes]=q[yes];m[yes]=n[yes];r[yes]=u[yes]
    dd[(dd==0)&(d>0)]=i+1;bb[(bb==0)&(b>0)]=i+1
 return k,e,m,dd,bb,r
def check():
 assert TABLE[:,1].sum()==7343 and TABLE[:,0].sum()==11264
 np.testing.assert_equal(np.bincount(TABLE[TABLE[:,0]>0,3]),[0,0,0,0,0,0,0,0,1152,3840,4032,1824,384,32])
 x=np.array([i for i in range(16) if 5070>>i&1]+[12]*6)[None,:]
 assert cuts(x//4,x%4)[0][0]==8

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
        return np.sum(z[:,C:,None]>q[:,None,:],axis=2),np.sum(z[:,C-1:-1,None]>q[:,None,:],axis=2)
    a,x=fields(r);b,y=fields(v);c,z=fields(wick)
    k,e,m,d,f,rp=cuts(a,b);l,le,lm,_,_,lr=cuts(x,y);wk,we,wm,_,_,wr=cuts(c,b)
    context=np.c_[np.ones(len(a)),a.mean(1)/3,b.mean(1)/3,c.mean(1)/3,np.mean(a!=b,axis=1),np.mean(a!=c,axis=1),np.mean(b!=c,axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,e,m,r=0):
        return np.c_[t/W,e/16,m/24,np.broadcast_to(r,t.shape)/6]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,e,m,rp),norepair=token(k,e,m),count=token(k,e,zero),lag=token(l,le,lm,lr),matched=token(k,np.where(va,le,0),np.where(va,lm,0),np.where(va,lr,0)),duration=token(k,zero,zero),histogram=token(zero,zero,zero),degree=token(d,zero,zero),double=token(f,zero,zero),wick=token(wk,we,wm,wr)).items():
        z=np.zeros((len(end),context.shape[1]+4));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-4]>0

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
        mon=has[ii]; arm_active=has&(z[:,-4]>0); counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()),active_train=int((long&arm_active).sum()),active_short=int((short&arm_active).sum()),active_early=int((early&arm_active).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any() and (name=='histogram' or (train&arm_active).sum()>=40):pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))





