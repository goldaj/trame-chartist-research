"""D1-1154: discordant covariance under a rotating synthetic mask."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1154-pairwise-mask-validity-pre"
W=12
C=24
BITS=np.array([[(v>>i)&1 for i in range(3)] for v in range(8)])
PAIR=1-2*(BITS[:,[0,0,1]]!=BITS[:,[1,2,2]]).astype(int)
def cuts(w,joint=False,mode="main"):
    z=np.zeros(len(w),int);k,r,c,e=[z.copy() for i in range(4)]
    p=np.zeros((len(w),3),int);n=np.zeros(3,int);ready=np.zeros(len(w),bool)
    for i in range(W):
        mask=[i%3] if mode not in ("sync","phase") else ([0,1,2] if mode=="sync" else [(i+1)%3])
        p[:,mask]+=PAIR[w[:,i]][:,mask];n[mask]+=1
        if n.min()<2:continue
        a,b,d=n;x,y,z0=p.T;A=a*b*d
        X=x*b*d;Y=y*a*d;Z=z0*a*b
        det=A*A+2*x*y*z0*A-X*X-Y*Y-Z*Z
        pole=np.minimum.reduce([A+X+Y+Z,A+X-Y-Z,A-X+Y-Z,A-X-Y+Z])
        bad=(det<0) if mode!="tet" else (pole<0)
        if mode=="triangle":bad=x*y*z0<0
        if mode=="positive":bad=(det<0)&(x>0)&(y>0)&(z0>0)
        q=(k==0)&bad
        if not (joint or mode in ("triangle","positive")):q&=ready
        k[q]=i+1;r[q]=(p[q]>0).sum(axis=1);c[q]=np.minimum(12,np.rint(12*np.maximum(0,-det[q])/A**2)).astype(int)
        e[q]=(pole[q]<0).astype(int);ready|=~bad
        if mode=="sync":assert not bad.any() and (pole>=0).all()
    return k,r,c,e,z,z
def check():
    w=(((np.arange(1<<W)[:,None]>>np.arange(W))&1)*7).astype(int)
    w[:,::3]^=1
    assert (cuts(w,mode="sync")[0]==0).all()
    w=np.array([[7]*6+[6,7,7,7,7,7]])
    assert cuts(w)[0][0]==7
    assert cuts(w,mode="positive")[0][0]==7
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
    wk=np.divide(u,span,out=np.zeros_like(u),where=span>0)
    a0=letters(diff);b=letters(wk[:,1:]);vol=np.diff(np.log1p(v),axis=1)
    code=lambda x,y,z: ((x[:,-W:]>0).astype(int)+2*(y[:,-W:]>0).astype(int)+4*(z[:,-W:]>0).astype(int))
    a=code(diff,wk[:,1:],vol);d=code(diff,wk[:,:-1],vol);v=code(diff,vol,wk[:,1:])
    k,m,g,r,f,l=cuts(a)
    kl,ml,gl,il,*_=cuts(d)
    kw,mw,gw,iw,*_=cuts(v)
    kr,mr,gr,ir,*_=cuts(a[:,::-1])
    context=np.c_[np.ones(len(a)),*[np.mean(z==j,1) for z in (a0,b) for j in range(4)]]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,m,r):return np.c_[t/W,p/W,m/W,r/W]
    for name,val in dict(front=token(k,m,g,r),masked=token(k,m,zero,r),best_only=token(k,m,zero,zero),triangle=token(*cuts(a,mode="triangle")[:4]),positive=token(*cuts(a,mode="positive")[:4]),tet=token(*cuts(a,mode="tet")[:4]),phase=token(*cuts(a,mode="phase")[:4]),sync=token(*cuts(a,mode="sync")[:4]),lag=token(kl,ml,gl,il),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(kw,mw,gw,iw),reversed=token(kr,mr,gr,ir),joint=token(*cuts(a,joint=True)[:4])).items():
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











