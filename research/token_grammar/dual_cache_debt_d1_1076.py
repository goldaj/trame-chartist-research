"""D1-1076: first concurrent FIFO/LRU overhead over closed-prefix optimum."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1076-dual-cache-debt-pre"
W=8
C=24
def cuts(w):
    count=len(w);z=np.zeros(count,dtype=int)
    k,m,b,q,f,fl=[z.copy() for _ in range(6)]
    costs=np.full((16,count),30,dtype=np.int8);costs[0]=0
    F0,F1,L0,L1=[np.full(count,-1,dtype=np.int8) for _ in range(4)]
    fn=z.copy();ln=z.copy()
    for i in range(W):
        x=w[:,i]
        ncost=np.full_like(costs,30)
        for v in range(4):
            sel=x==v;bit=1<<v
            for old in (0,1,2,4,8,3,5,6,9,10,12):
                if old&bit:
                    ncost[old,sel]=np.minimum(ncost[old,sel],costs[old,sel])
                else:
                    if old.bit_count()<2:jars=[old|bit]
                    else:jars=[(old^(1<<j))|bit for j in range(4) if (old>>j)&1]
                    for dest in jars:ncost[dest,sel]=np.minimum(ncost[dest,sel],costs[old,sel]+1)
        costs=ncost;opt=costs.min(0)
        miss=(F0!=x)&(F1!=x);fn+=miss
        F0,F1=np.where(miss,F1,F0),np.where(miss,x,F1)
        miss=(L0!=x)&(L1!=x);ln+=miss
        move=L1!=x
        L0,L1=np.where(move,L1,L0),np.where(move,x,L1)
        a=fn-opt;b0=ln-opt
        assert np.all((a>=0)&(b0>=0))
        f[(f==0)&(a>0)]=i+1
        fl[(fl==0)&(b0>0)]=i+1
        hit=(k==0)&(a>0)&(b0>0)
        k[hit]=i+1;m[hit]=opt[hit];b[hit]=a[hit];q[hit]=b0[hit]
    return k,m,b,q,f,fl
def check():
    w=(np.arange(4**W)[:,None]//(4**np.arange(W)))%4
    a=cuts(w)
    np.testing.assert_equal(np.bincount(a[0],minlength=9),[34792,0,0,0,6144,7680,6528,5472,4920])
    x=cuts(np.array([[0,1,2,1,0,0,0,0],[1,2,0,1,0,0,0,0]]))
    assert x[0].tolist()==[0,4] and x[1][1]==3 and x[2][1]==x[3][1]==1
def letters(z):
    m=np.median(np.abs(z[:,:C]),axis=1)[:,None]
    p=z[:,-W:];strong=np.abs(p)>m
    return np.where(p>0,2+strong,1-strong).astype(int)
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
    span=h-l;u=(h-np.maximum(o,c))-(np.minimum(o,c)-l)
    diff=np.diff(log,axis=1)
    a=letters(diff);lag=letters(np.diff(np.c_[log[:,:1],log[:,:-1]],axis=1))
    w=letters(np.diff(np.log1p(v),axis=1))
    lut=np.arange(4**W)[:,None]//(4**np.arange(W))%4
    table=cuts(lut)
    def lookup(x):
        ix=x@(4**np.arange(W))
        return tuple(v[ix] for v in table)
    k,m,g,r,f,l=lookup(a)
    kl,ml,gl,il,_,_=lookup(lag)
    kw,mw,gw,iw,_,_=lookup(w)
    kr,mr,gr,ir,_,_=lookup(a[:,::-1])
    context=np.c_[np.ones(len(a)),*[np.mean(a==j,1) for j in range(4)]]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,m,r):return np.c_[t/W,p/W,m/W,r/W]
    for name,val in dict(front=token(k,m,g,r),masked=token(k,m,zero,r),best_only=token(k,m,zero,zero),eligible=token(f,zero,zero,zero),lru=token(l,zero,zero,zero),lag=token(kl,ml,gl,il),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(kw,mw,gw,iw),reversed=token(kr,mr,gr,ir)).items():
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
    local=ok&active
    mm=local[ii]
    for name in ("front","masked","best_only","duration","histogram"):
        w=mat[name];pkey="route_"+name;pp[pkey]=q.copy()
        if (long&local).sum()>=40 and mm.any():
            pp[pkey][mm]=np.clip(q[mm]+.5*fit(w,yy,long&local,ii[mm]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_joint=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-2]*W).astype(int),minlength=16).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))





















