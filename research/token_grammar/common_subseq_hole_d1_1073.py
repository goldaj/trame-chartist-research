"""D1-1073: composition gaps in longest common subsequences."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1073-common-subseq-hole-pre"
W=7
C=24
def cuts(a,b):
    # Every mature window is looked up by two simultaneous streams.
    cut,Lhit,Hhit,Bhit= [np.zeros(len(a),int) for _ in range(4)]
    if not len(a):return cut,Lhit,Hhit,Bhit
    L=np.zeros((W+1,W+1,len(a)),np.uint8)
    S=np.ones((W+1,W+1,len(a)),np.int16)
    H=np.array([max(0,m.bit_length()-(m&-m).bit_length()+1-m.bit_count()) for m in range(256)])
    lo=np.array([(m&-m).bit_length()-1 for m in range(256)])
    hi=np.array([m.bit_length()-1 for m in range(256)])
    for i in range(1,W+1):
        for j in range(1,W+1):
            eq=a[:,i-1]==b[:,j-1]
            z=np.where(eq,L[i-1,j-1].astype(int)+1,-1)
            u=L[i-1,j];v=L[i,j-1]
            m=np.maximum(np.maximum(u,v),z)
            L[i,j]=m
            S[i,j]=np.where(u==m,S[i-1,j],0)|np.where(v==m,S[i,j-1],0)|np.where(z==m,S[i-1,j-1]<<a[:,i-1],0)
        n=i
        mask=S[n,n]; yes=(cut==0)&(H[mask]>0)
        cut[yes]=n;Lhit[yes]=L[n,n,yes];Hhit[yes]=H[mask[yes]];Bhit[yes]=hi[mask[yes]]-lo[mask[yes]]
    return cut,Lhit,Hhit,Bhit
def check():
    s=np.arange(4**W)[:,None]//(4**np.arange(W))
    a=s%2;b=s//2%2
    x=cuts(a,b)
    np.testing.assert_equal(np.bincount(x[0],minlength=8),[15892,0,0,0,128,96,128,140])
    for u,v in zip(x,cuts(b,a)):np.testing.assert_equal(u,v)
    q=cuts(np.array([[0,0,1,1,0,0,0],[0,1,0,1,0,1,0]]),np.array([[1,1,0,0,0,0,0],[1,0,1,0,1,0,1]]))
    assert q[0].tolist()==[4,0] and q[1][0]==2 and q[2][0]==1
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
    va=(np.diff(log,axis=1)>0).astype(np.int16)
    vb=(u>0).astype(np.int16)
    vv=(np.diff(np.log1p(v),axis=1)>0).astype(np.int16)
    a=va[:,-W:];b=vb[:,-W:];d=vb[:,-W-1:-1]
    lut=np.arange(4**W)[:,None]//(4**np.arange(W))
    table=cuts(lut%2,lut//2%2)
    def lookup(x,y):
        ix=(x+2*y)@(4**np.arange(W))
        return tuple(v[ix] for v in table)
    k,n,holes,spread=lookup(a,b)
    kl,nl,hl,sl=lookup(a,d)
    kv,nv,hv,sv=lookup(a,vv[:,-W:])
    kr,nr,hr,sr=lookup(a,b[:,::-1])
    context=np.c_[np.ones(len(a)),a.mean(1),b.mean(1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,m,r):return np.c_[t/W,p/W,m/W,r/W]
    for name,val in dict(front=token(k,n,holes,spread),masked=token(k,n,zero,spread),best_only=token(k,n,zero,zero),eligible=token(kr,nr,hr,sr),lag=token(kl,nl,hl,sl),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(kv,nv,hv,sv)).items():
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


















