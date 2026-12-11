"""D1-1093: first checker-balanced yet domino-untilable prefix after a tileable prefix."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1093-checker-balance-domino-failure-pre"
W=8
C=24
FREE=np.array([6,5,7,3])
def fill(used,out):
    if used==7:return 1<<out
    b=((~used)&7)&-((~used)&7)
    v=fill(used|b,out|b)
    if b<4 and not ((b*2)&used):v|=fill(used|b|b*2,out)
    return v
TRANS=np.zeros((4,256),int)
for j,c in enumerate(FREE.tolist()):
    leaves=[fill(b|(~c&7),0) if not b&~c else 0 for b in range(8)]
    for S in range(256):
        for b in range(8):
            if S&(1<<b):TRANS[j,S]|=leaves[b]
M=np.array([i.bit_count() for i in range(256)])
def cuts(w,parity=False):
    n=len(w);z=np.zeros(n,int)
    k,m,b,q,f,l,seen,balance,count=[z.copy() for _ in range(9)]
    F=np.ones(n,int);cells=(FREE[w][:,:,None]&(1<<np.arange(3)))!=0
    for i in range(W):
        j=i+1
        col=cells[:,i]
        F=TRANS[w[:,i],F]
        count+=col.sum(1)
        balance+=col@np.array([1,-1,1])*(-1 if i%2 else 1)
        even=(count%2)==0
        balanced=balance==0
        eligible=seen>0
        f[(f==0)&eligible&balanced]=j
        if i>=1:
            block=cells[:,:j]
            nbr=np.pad(block[:,:-1],((0,0),(1,0),(0,0)))|np.pad(block[:,1:],((0,0),(0,1),(0,0)))
            nbr|=np.pad(block[:,:,:-1],((0,0),(0,0),(1,0)))|np.pad(block[:,:,1:],((0,0),(0,0),(0,1)))
            isolated=(block&~nbr).any(axis=(1,2))
            l[(l==0)&eligible&balanced&isolated]=j
        hit=(k==0)&eligible&(even if parity else balanced)&((F&1)==0)
        k[hit]=j;m[hit]=j-seen[hit];b[hit]=M[F[hit]];q[hit]=np.where(F[hit]==0,1,2)
        if i>0:seen[(seen==0)&balanced&((F&1)!=0)]=j
    return k,m,b,q,f,l
def check():
    w=(np.arange(4**W)[:,None]>>np.arange(0,W*2,2))&3
    np.testing.assert_equal(np.bincount(cuts(w)[0],minlength=9),[64126,0,0,0,0,0,384,272,754])
    x=cuts(np.array([[int(t) for t in s] for s in ("00100100","11000000")]))
    assert x[0].tolist()==[6,0] and x[1][0]==4 and x[2][0]==0 and x[3][0]==1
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
    a=letters(diff);b=letters(wk[:,1:]);d=letters(wk[:,:-1])
    v=letters(np.diff(np.log1p(v),axis=1))
    k,m,g,r,f,l=cuts(a)
    kl,ml,gl,il,*_=cuts(d)
    kw,mw,gw,iw,*_=cuts(v)
    kr,mr,gr,ir,*_=cuts(a[:,::-1])
    context=np.c_[np.ones(len(a)),*[np.mean(z==j,1) for z in (a,b) for j in range(4)]]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,m,r):return np.c_[t/W,p/W,m/W,r/W]
    for name,val in dict(front=token(k,m,g,r),masked=token(k,m,zero,r),best_only=token(k,m,zero,zero),eligible=token(f,zero,zero,zero),any_gap=token(l,zero,zero,zero),lag=token(kl,ml,gl,il),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(kw,mw,gw,iw),reversed=token(kr,mr,gr,ir),parity_only=token(*cuts(a,parity=True)[:4])).items():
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



































