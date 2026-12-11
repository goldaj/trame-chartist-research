"""H1-1135: visibility paths with distinct compulsory vertices."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1135-visible-mandatory-pre"
W=8
C=24
POW=3**np.arange(W-1,-1,-1)
def shortest(w):
    n=len(w);d=[0]+[n]*(n-1);m=[1]+[0]*(n-1);paths=[1]+[0]*(n-1)
    for j in range(1,n):
        for i in range(j):
            if j>i+1 and max(w[i+1:j])>=min(w[i],w[j]):continue
            u=d[i]+1; z=m[i]|(1<<j)
            if u<d[j]:d[j]=u;m[j]=z;paths[j]=paths[i]
            elif u==d[j]:m[j]&=z;paths[j]+=paths[i]
    return d[-1],m[-1].bit_count()-2,paths[-1]
def brute(w):
    n=len(w);d=n;m=0;z=0
    for k in range(1<<(n-2)):
        order=[0]+[i for i in range(1,n-1) if k&(1<<(i-1))]+[n-1]
        if not all(j==i+1 or max(w[i+1:j])<min(w[i],w[j]) for i,j in zip(order,order[1:])):continue
        r=len(order)-1
        if r<d:d,m,z=r,k,1
        elif r==d:m&=k;z+=1
    return d,m.bit_count(),z
def word(i,n):return [int((i//3**j)%3) for j in range(n-1,-1,-1)]
TABLE={n:np.array([shortest(word(i,n)) for i in range(3**n)]) for n in range(5,W+1)}
def cuts(a,b):
    shape=len(a);k,d,g,p,e=[np.zeros(shape,int) for _ in range(5)]
    for n,T in TABLE.items():
        w=POW[-n:];A=T[a[:,:n]@w];B=T[b[:,:n]@w]
        eq=(A[:,0]==B[:,0])&(A[:,0]>=2)
        e[(e==0)&eq]=n
        hit=(k==0)&eq&((A[:,1]==0)!=(B[:,1]==0))
        k[hit]=n;d[hit]=A[hit,0];g[hit]=A[hit,1]-B[hit,1];p[hit]=A[hit,2]-B[hit,2]
    return k,d,g,p,e
def check():
    T=TABLE[5]
    assert all(tuple(x)==brute(word(i,5)) for i,x in enumerate(T))
    pair=None
    for i,(d,m,p) in enumerate(T):
        other=np.flatnonzero((T[:,0]==d)&((T[:,1]==0)!=(m==0)))
        if d>=2 and len(other):
            pair=(word(i,5),word(int(other[0]),5));break
    assert pair is not None
    a,b=[np.array([w+[0,0,0]]) for w in pair]
    k,*_=cuts(a,b);assert k[0]==5
    a[:,5:]=2;b[:,5:]=1
    assert cuts(a,b)[0][0]==5
    assert tuple(shortest(pair[0]))!=tuple(shortest(pair[1]))
def disjoint(origins,unit):
    if len(origins)==0:return 0
    n=0;last=origins[0]-W*unit
    for x in origins:
        if x-last>=W*unit:n+=1;last=x
    return n
def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    unit=np.maximum(h-l,1e-100)
    code=lambda x:np.where(h>l,np.minimum(2,np.maximum(0,(3*(x-l)/unit).astype(int))),1)
    a=code(c)[:,C:];b=code(o)[:,C:];x=code(c)[:,C-1:-1]
    k,d,g,p,s=cuts(a,b);l,ld,lg,lp,_=cuts(x,code(o)[:,C-1:-1])
    context=np.c_[np.ones(len(a)),(a==0).mean(1),(a==1).mean(1),(b==0).mean(1),(b==1).mean(1),np.mean(a!=b,axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d/W,g/W,p/W]
    for name,val in dict(front=token(k,d,g,p),masked=token(k,d,zero,zero),lag=token(l,ld,lg,lp),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),equal=token(s,zero,zero,zero)).items():
        z=np.zeros((len(end),context.shape[1]+4));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2012-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.H1),disjoint_train=disjoint(ts[long&active],tr.H1),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))










