"""D1-1064: priority-constrained loss of height optimality."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1064-priority-tree-height-pre"
W=5
C=24
def trees(p):
    n=p.shape[1];z=np.zeros(len(p),int)
    opt={(j,j):z for j in range(n+1)};greedy=opt.copy()
    for k in range(1,n+1):
        for l in range(n-k+1):
            r=l+k;top=p[:,l:r].max(1)
            o=np.full(len(p),99);g=o.copy()
            for j in range(l,r):
                yes=p[:,j]==top
                v=1+np.maximum(opt[l,j],opt[j+1,r])
                o=np.where(yes,np.minimum(o,v),o)
                g=np.where(yes&(g==99),1+np.maximum(greedy[l,j],greedy[j+1,r]),g)
            opt[l,r]=o;greedy[l,r]=g
    return opt[0,n],greedy[0,n]
def cuts(x,y):
    f=np.zeros(len(x),int); g=f.copy();s=f.copy();m=f.copy();b=f.copy()
    prior=f.copy();baseline=0
    for n in range(1,W+1):
        o=np.argsort(x[:,:n],axis=1,kind="stable")
        p=np.take_along_axis(y[:,:n],o,axis=1)
        opt,greedy=trees(p);base=n.bit_length()
        if n>=4:
            interior=(x[:,n-1]>x[:,:n-1].min(1))&(x[:,n-1]<x[:,:n-1].max(1))
            simple=(g==0)&interior&(prior==baseline)&(greedy>base)
            g[simple]=n
            yes=(f==0)&interior&(prior==baseline)&(opt>base)
            f[yes]=n;s[yes]=(opt-base)[yes];m[yes]=(greedy-opt)[yes];b[yes]=np.argmax(o[yes]==(n-1),axis=1)+1
        prior=opt;baseline=base
    return f,s,m,b,g
def check():
    w=(np.arange(9**W)[:,None]//(9**np.arange(W)))%9
    f,s,m,_,_=cuts(w//3,w%3)
    np.testing.assert_equal(np.bincount(f,minlength=6),[56033,0,0,0,0,3016])
    assert ((f>0)&(m>0)).sum()==948
    w=np.array([[7,0,0,0,3],[7,3,0,0,0]])
    assert cuts(w//3,w%3)[0].tolist()==[5,0]
def symbols(x):
    med=np.median(np.abs(x[:,:C]),axis=1)
    z=x[:,C:]
    return (np.sign(z)*(np.abs(z)>med[:,None])).astype(int)+1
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
    a=symbols(np.diff(log,axis=1))
    b=symbols(np.divide(u,span,out=np.zeros_like(u),where=span>0)[:,1:])
    lagx=symbols(np.diff(np.c_[log[:,:1],log[:,:-1]],axis=1))
    lagy=symbols(np.divide(u,span,out=np.zeros_like(u),where=span>0)[:,:-1])
    v=symbols(np.diff(np.log1p(v),axis=1))
    k,p,m,rank,g=cuts(a,b);l,lp,lm,lr,_=cuts(lagx,lagy);wk,wp,wm,wr,_=cuts(a,v)
    context=np.c_[np.ones(len(a)),*[np.mean(z==j,axis=1) for z in (a,b) for j in range(3)]]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,m,rank):return np.c_[t/W,m/W,p/W,rank/W]
    for name,val in dict(front=token(k,p,m,rank),masked=token(k,p,zero,rank),best_only=token(k,zero,m,rank),eligible=token(g,zero,zero,zero),lag=token(l,lp,lm,lr),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wp,wm,wr)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_joint=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-1]*5).astype(int),minlength=16).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
















