"""D1-1058: split between pairwise agreement and positional rank."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1058-preference-rules-split-pre"
from functools import lru_cache
W=7
C=24
from itertools import permutations
P=np.array(list(permutations((0,1,2))))
RANK=np.argsort(P,axis=1)
BO=2-RANK
# The explicit integers in each term count the three pairwise agreements.
PA=np.array([[sum(int(r[q[i]]<r[q[j]]) for i,j in ((0,1),(0,2),(1,2))) for q in P] for r in RANK])
BIT=1<<P[:,0]
BMAP=np.array([0,1,2,0,3,0,0,0])
def cuts(w):
    clean=np.ones(len(w),bool)
    bo=np.zeros((len(w),3),int);ke=np.zeros((len(w),6),int)
    b=np.zeros(len(w),int);k=b.copy();f=b.copy();e=b.copy();o=b.copy();jb=b.copy();jk=b.copy()
    for n in range(1,W+1):
        ballot=w[:,n-1];clean&=ballot>=0
        bo+=BO[ballot];ke+=PA[ballot]
        bm=(bo==bo.max(1,keepdims=True))@np.array([1,2,4])
        km=np.bitwise_or.reduce((ke==ke.max(1,keepdims=True))*BIT,axis=1)
        if n>=4:
            agree=clean&(BMAP[bm]>0)&(bm==km)
            change=clean&(BMAP[b]>0)&(b==k)&(BMAP[bm]>0)&(BMAP[km]>0)&(bm!=km)&(f==0)
            f[change]=n;o[change]=BMAP[b[change]];jb[change]=BMAP[bm[change]];jk[change]=BMAP[km[change]]
            e[agree & (e==0)]=n
        b,k=bm,km
    return f,o,jb,jk,e
def check():
    w=(np.arange(6**W)[:,None]//(6**np.arange(W-1,-1,-1)))%6
    f,*_=cuts(w)
    np.testing.assert_equal(np.bincount(f,minlength=8),[277656,0,0,0,0,864,0,1416])
    x=cuts(np.array([[int(c) for c in y] for y in ('0004323','0012253')]))
    assert x[0].tolist()==[7,0] and x[2][0]==2 and x[3][0]==1
def ballot(s):
    x=np.argsort(-s,axis=2,kind="stable")
    bit=np.all(x[:,:,None,:]==P[None,None,:,:],axis=3).argmax(2)
    ok=(s[:,:,0]!=s[:,:,1])&(s[:,:,0]!=s[:,:,2])&(s[:,:,1]!=s[:,:,2])
    return np.where(ok,bit,-1)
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
    i=np.arange(C+1,C+W+1)
    log=np.log(c)
    def score(i):return np.stack([(log[:,i]-log[:,i-m])/np.sqrt(m) for m in (1,2,4)],axis=2)
    a=ballot(score(i));x=ballot(score(i-1))
    span=h-l;u=(h-np.maximum(o,c))-(np.minimum(o,c)-l)
    wick=np.divide(u,span,out=np.zeros_like(u),where=span>0)
    cs=np.c_[np.zeros(len(wick)),np.cumsum(wick,axis=1)]
    b=ballot(np.stack([(cs[:,i+1]-cs[:,i+1-m])/np.sqrt(m) for m in (1,2,4)],axis=2))
    k,d,g,p,s=cuts(a);l,ld,lg,lp,_=cuts(x);wk,wd,wg,wp,_=cuts(b)
    context=np.c_[np.ones(len(a)),*[np.mean((P[a,k]==j)&(a>=0),axis=1) for k in range(3) for j in range(3)],np.mean(a<0,axis=1),np.mean(a!=b,axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d/3,g/3,p/3]
    for name,val in dict(front=token(k,d,g,p),masked=token(k,d,g,zero),best_only=token(k,d,zero,p),eligible=token(s,zero,zero,zero),lag=token(l,ld,lg,lp),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wd,wg,wp)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_joint=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-2]*3+mat["front"][ii][(ok&active)[ii],-1]*12).astype(int),minlength=16).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))












