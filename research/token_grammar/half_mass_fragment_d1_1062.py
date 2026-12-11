"""D1-1062: exact half mass no longer contiguous."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1062-half-mass-fragment-pre"
W=8
C=24
def cuts(w):
    f=np.zeros(len(w),int); g=f.copy();k=f.copy();b=f.copy();a=f.copy()
    had=np.zeros(len(w),bool)
    z=np.c_[np.zeros(len(w),int),np.cumsum(w,axis=1)]
    for n in range(3,W+1):
        tot=z[:,n]; even=(tot%2==0)
        cont=np.zeros(len(w),bool)
        for i in range(n):
            for j in range(i+1,n+1):cont|=2*(z[:,j]-z[:,i])==tot
        g[(g==0)&cont]=n
        at=np.flatnonzero(even&~cont&had&(f==0))
        had|=cont
        if n<4 or not len(at):continue
        ww=w[at,:n];hh=tot[at]//2
        best=np.full(len(at),n+1);blocks=best.copy();ways=np.zeros(len(at),int)
        for m in range(1,1<<n):
            bits=[j for j in range(n) if (m>>j)&1]
            yes=ww[:,bits].sum(1)==hh
            ways+=yes;size=len(bits);group=(m&~(m<<1)).bit_count()
            better=yes&((size<best)|((size==best)&(group<blocks)))
            best[better]=size;blocks[better]=group
        take=ways>0;i=at[take]
        f[i]=n;k[i]=best[take];b[i]=blocks[take];a[i]=ways[take]
    return f,k,b,a,g
def check():
    w=1+(np.arange(4**W)[:,None]>>np.arange(0,W*2,2))%4
    f,k,b,a,g=cuts(w)
    np.testing.assert_equal(np.bincount(f,minlength=9),[52469,0,0,0,1536,3008,3264,2952,2307])
    assert np.all(a%2==0) and np.all(b[f>0]>=2)
    assert cuts(np.array([[2,4,2,1,1,1,1,1],[4,2,2,1,1,1,1,1]]))[0].tolist()==[5,0]
def symbols(u):
    med=np.median(u[:,:C],axis=1)
    z=u[:,C:]
    return 1+(z>.5*med[:,None]).astype(int)+(z>med[:,None]).astype(int)+(z>2*med[:,None]).astype(int)
def disjoint(origins,unit):
    if len(origins)==0:return 0
    n=0;last=origins[0]-W*unit
    for x in origins:
        if x-last>=W*unit:n+=1;last=x
    return n
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    log=np.log(c)
    a=symbols(np.abs(np.diff(log,axis=1)))
    xx=symbols(np.abs(np.diff(np.c_[log[:,:1],log[:,:-1]],axis=1)))
    span=h-l;u=(h-np.maximum(o,c))-(np.minimum(o,c)-l)
    wick=np.divide(u,span,out=np.zeros_like(u),where=span>0)
    b=symbols(np.abs(wick[:,1:]))
    f,k,g,z,e=cuts(a);l,lk,lg,lz,_=cuts(xx);wk,wkk,wg,wz,_=cuts(b)
    context=np.c_[np.ones(len(a)),*[np.mean(a==j,axis=1) for j in range(1,5)]]
    out={};zero=np.zeros(len(f),int)
    def token(t,k,g,z):return np.c_[t/W,k/W,g/W,z/(1<<W)]
    for name,val in dict(front=token(f,k,g,z),masked=token(f,k,g,zero),best_only=token(f,zero,zero,z),eligible=token(e,zero,zero,zero),lag=token(l,lk,lg,lz),duration=token(f,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wkk,wg,wz)).items():
        q=np.zeros((len(end),context.shape[1]+4));q[valid]=np.c_[context,val];out[name]=q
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
    local=ok&active
    mm=local[ii]
    for name in ("front","masked","best_only","duration","histogram"):
        w=mat[name];pkey="route_"+name;pp[pkey]=q.copy()
        if (long&local).sum()>=40 and mm.any():
            pp[pkey][mm]=np.clip(q[mm]+.5*fit(w,yy,long&local,ii[mm]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_joint=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-2]*8).astype(int),minlength=16).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))














