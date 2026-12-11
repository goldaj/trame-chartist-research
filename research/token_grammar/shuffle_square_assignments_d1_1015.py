"""D1-1015: count asynchronous route assignments."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1015-shuffle-square-assignments-pre"
W=8
C=24
POW=3**np.arange(8)
MASK={k:[(tuple(j for j in range(k) if (m>>j)&1),tuple(j for j in range(k) if not (m>>j)&1)) for m in range(1,1<<k,2) if m.bit_count()==k//2] for k in range(4,9,2)}
def scan(w):
    k=even=contig=parity=anyroot=0;number=span=changes=ways=balance=0
    for i in range(4,9,2):
        p=w[:i];h=i//2
        if any(p.count(a)%2 for a in range(3)):continue
        if not even:even=i
        c=p[:h]==p[h:];a=p[::2]==p[1::2]
        if c and not contig:contig=i
        if a and not parity:parity=i
        roots=set();alloc=0;gap=99
        for x,y in MASK[i]:
            rx=tuple(p[j] for j in x)
            if rx==tuple(p[j] for j in y):
                roots.add(rx);alloc+=1
                net=0;peak=0
                for pos in range(i):
                    net+=1 if pos in x else -1
                    peak=max(peak,abs(net))
                gap=min(gap,peak)
        if roots and not anyroot:anyroot=i
        if roots and not (k or c or a):
            k=i;number=len(roots);ways=alloc;balance=gap
            span=sum(t[-1]-t[0] for t in roots)/number/2
            changes=sum(sum(t[j]!=t[j-1] for j in range(1,h)) for t in roots)/number/(h-1)
    return k,number,span,changes,even,contig,parity,anyroot,ways,balance
TABLE=np.array([scan([(n//p)%3 for p in (1,3,9,27,81,243,729,2187)]) for n in range(6561)])
def cuts(w):
    out=TABLE[(w@POW)].T
    return out[0].astype(int),*out[1:]
def check():
    k=TABLE[:,0].astype(int)
    np.testing.assert_equal(np.bincount(k,minlength=9),[5841,0,0,0,0,0,378,0,342])
    np.testing.assert_equal(np.bincount(TABLE[k>0,1].astype(int)),[0,714,6])
    np.testing.assert_equal(np.bincount(TABLE[k>0,8].astype(int)),[0,126,330,150,72,0,36,0,0,0,6])
    np.testing.assert_equal(np.bincount(TABLE[k>0,9].astype(int)),[0,0,540,180])
    w=np.array([[1,0,1,0,0,0,0,0],[1,1,0,0,0,0,0,0],[1,0,1,0,0,0,2,2]])
    np.testing.assert_equal(cuts(w)[0],[6,0,6])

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
    qc=np.quantile(r[:,:C],[1/3,2/3],axis=1).T
    qv=np.quantile(v[:,:C],[1/3,2/3],axis=1).T
    x=np.sum(r[:,C:,None]>qc[:,None,:],axis=2)
    y=np.sum(v[:,C:,None]>qv[:,None,:],axis=2)
    xl=np.sum(r[:,C-1:-1,None]>qc[:,None,:],axis=2)
    k,n,s,c,e,co,pa,ar,ways,bal=cuts(x);l,ln,ls,lc,_,_,_,_,lw,lb=cuts(xl);vk,vn,vs,vc,*_=cuts(y)
    context=np.c_[np.ones(len(x)),x.mean(1)/2,y.mean(1)/2,np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,n,s,c,w=0,b=0):
        return np.c_[t/W,n/2,s,c,np.broadcast_to(w,t.shape)/10,np.broadcast_to(b,t.shape)/4]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,n,s,c,ways,bal),noalloc=token(k,n,s,c),alloc_only=token(k,n,s,c,ways),lag=token(l,ln,ls,lc,lw,lb),matched=token(k,np.where(va,ln,0),np.where(va,ls,0),np.where(va,lc,0),np.where(va,lw,0),np.where(va,lb,0)),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),even=token(e,zero,zero,zero),contiguous=token(co,zero,zero,zero),parity=token(pa,zero,zero,zero),anyroot=token(ar,zero,zero,zero),volume=token(vk,vn,vs,vc),count=token(k,n,zero,zero)).items():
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
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-6]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,alloc_hist=np.bincount(np.rint(mat["front"][ii,-2]*10).astype(int)).tolist(),balance_hist=np.bincount(np.rint(mat["front"][ii,-1]*4).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
