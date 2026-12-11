"""D1-1009: number of minimal-split placements."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1009-split-jobs-repairs-pre"
W=5
C=24
from functools import lru_cache
B=[(0,2,1),(0,2,2),(1,3,1),(1,3,2),(2,4,1),(2,4,2),(1,1,1),(3,3,1),(0,4,3)]
A=[[m for m in range(1,32) if m.bit_count()==d and not (m & ~(((1<<(r-l+1))-1)<<l))] for l,r,d in B]
S=[[m for m in opts if ((m//(m&-m))&(1+m//(m&-m)))==0] for opts in A]
@lru_cache(None)
def step(state,j,solid):
    out=0
    while state:
        bit=state&-state;state^=bit;used=bit.bit_length()-1
        for m in (S if solid else A)[j]:
            if not used&m:out|=1<<(used|m)
    return out
PAIR=[[bool(step(step(1,a,False),b,False) and not step(step(1,a,True),b,True)) for b in range(9)] for a in range(9)]
WEIGHT=[9**i for i in range(5)]
@lru_cache(None)
def repairs(w):
    best=99;ways=0
    def search(i,used,cost):
        nonlocal best,ways
        if cost>best:return
        if i==len(w):
            if cost<best:best=cost;ways=0
            ways+=1
            return
        j=w[i]
        for m in A[j]:
            if not used&m:search(i+1,used|m,cost+(m not in S[j]))
    search(0,0,0)
    assert best==1 and ways>0
    return ways
def one(w):
    s=t=1;seen=0;gap=bad=pair=group=demand=freedom=ways=0;load=0
    for i,c in enumerate(w,1):
        previous=t;t=step(t,c,True);s=step(s,c,False);load+=B[c][2]
        if not pair and any((seen&(1<<b)) and PAIR[b][c] for b in range(9)):pair=i
        seen|=1<<c
        if not gap and s and not t:
            gap=i
            if not pair:group=i;demand=load;freedom=previous.bit_count();ways=repairs(tuple(sorted(w[:i])))
        if not bad and not s:bad=i
    return group,demand,freedom,gap,pair,bad,ways
TABLE=np.array([one([(i//p)%9 for p in WEIGHT]) for i in range(9**5)],int)
def cuts(w):
    return TABLE[(w@np.array(WEIGHT))].T
def check():
    k,_,_,g,*_=TABLE.T
    np.testing.assert_equal(np.bincount(g,minlength=6),[48870,0,4374,5265,540,0])
    assert (k>0).sum()==2673
    np.testing.assert_equal(np.bincount(TABLE[k>0,-1]),[0,486,972,972,0,0,243])
    np.testing.assert_equal(cuts(np.array([[8,6,7,0,0],[8,6,7,8,2]]))[0],[3,3])

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[valid]>0,np.log(c[valid]/o[valid]),0.)
    v=v[valid]
    qv=np.quantile(v[:,:C],[1/3,2/3],axis=1).T
    qr=np.quantile(r[:,:C],[1/3,2/3],axis=1).T
    x=np.sum(r[:,C:,None]>qr[:,None,:],axis=2)
    y=np.sum(v[:,C:,None]>qv[:,None,:],axis=2)
    yl=np.sum(v[:,C-1:-1,None]>qv[:,None,:],axis=2)
    map=np.array([[0,1,6],[2,3,8],[4,5,7]])
    k,d,p,g,pa,bad,way=cuts(map[x,y]); l,ld,lp,_,_,_,lw=cuts(map[x,yl])
    m=np.c_[np.ones(len(x)),x.mean(1)/2,y.mean(1)/2,np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    zero=np.zeros(len(k),int)
    def token(t,d,p,ways=0):
        return np.c_[t/W,d/5,p/32,np.broadcast_to(ways,t.shape)/6,zero]
    ml=(l>0)&(l<=k)
    for name,val in dict(front=token(k,d,p,way),noways=token(k,d,p),lag=token(l,ld,lp,lw),matched=token(k,np.where(ml,ld,0),np.where(ml,lp,0),np.where(ml,lw,0)),duration=token(k,zero,zero),histogram=token(zero,zero,zero),anygap=token(g,zero,zero),pairgap=token(pa,zero,zero),splitfail=token(bad,zero,zero),demand=token(k,d,zero)).items():
        z=np.zeros((len(end),m.shape[1]+5));z[valid]=np.c_[m,val];out[name]=z
    return out,valid,out["front"][:,-5]>0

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,ways_hist=np.bincount(np.rint(mat["front"][ii,-2]*6).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
