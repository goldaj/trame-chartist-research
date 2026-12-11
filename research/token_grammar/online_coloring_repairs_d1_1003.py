"""D1-1003: count exact two-move recolorings."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1003-online-coloring-repairs-pre"
W=7
C=24
B=np.array([[0,1],[1,2],[2,3],[3,4],[0,2],[2,4]])
def cuts(symbols):
    n,w=symbols.shape
    m=np.zeros((n,w),int);occ=np.zeros((n,5),int);ncol=0*np.arange(n)
    k=ncol.copy(); crowd=k.copy(); third=k.copy(); optimum=k.copy()
    rr=np.arange(n)
    for i in range(w):
        a,b=B[symbols[:,i]].T
        z=((1<<(b-a+1))-1)<<a
        slot=((m&z[:,None])==0).argmax(1)
        m[rr,slot]|=z
        ncol=np.maximum(ncol,slot+1)
        occ+=(np.arange(5)>=a[:,None])&(np.arange(5)<=b[:,None])
        h=occ.max(1)
        hit=(k==0)&(ncol>h)
        k[hit]=i+1;crowd[hit]=h[hit]
        third[(third==0)&(ncol>=3)]=i+1;optimum[(optimum==0)&(h>=3)]=i+1
    return k,crowd,third,optimum

def repair(word,k,h):
    intervals=[(int((1<<(B[j,1]-B[j,0]+1))-1)<<int(B[j,0])) for j in word[:k]]
    slots=[]; colors=[]
    for z in intervals:
        c=next((i for i,m in enumerate(slots) if not m&z),len(slots))
        if c==len(slots):slots.append(0)
        slots[c]|=z;colors.append(c)
    assert slots[-1]==intervals[-1] and len(slots)==h+1
    n=0
    for i,(z,a) in enumerate(zip(intervals[:-1],colors[:-1])):
        old=slots[a]^z
        if not old&intervals[-1]:
            n+=sum(1 for b,other in enumerate(slots[:h]) if b!=a and not z&other)
    return n

def repairs(symbols,k,h):
    q=np.zeros(len(k),int)
    for i in np.flatnonzero(k):
        q[i]=repair(symbols[i],int(k[i]),int(h[i]))
    return q

def check():
    w=(np.arange(279936)[:,None]//(6**np.arange(7)))%6
    bins=np.zeros(8,int);repairset=set()
    for row in np.array_split(w,16):
        k,h,*_=cuts(row);bins+=np.bincount(k,minlength=8)
        n=repairs(row,k,h);assert (n[k>0]>0).all()
        repairset.update(n[k>0])
        for t in range(4,8):
            z=row[k==t].copy();z[:,t:]=(z[:,t:]+3)%6
            b,c,*_=cuts(z);np.testing.assert_equal(b,k[k==t]);np.testing.assert_equal(c,h[k==t])
    assert len(repairset)>1
    np.testing.assert_equal(bins,[263792,0,0,0,5184,2304,5664,2992])
    np.testing.assert_equal(cuts(np.array([[0,3,1,2],[0,1,2,3]]))[0],[4,0])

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
    vm=np.median(v[:,:C],axis=1)
    qq=np.quantile(r[:,:C],[.25,.5,.75],axis=1)
    x=np.sum(r[:,C:,None]>qq.T[:,None,:],axis=2)
    y=v[:,C:]>vm[:,None]; yl=v[:,C-1:-1]>vm[:,None]
    def word(b):
        return np.where(b&(x==0),4,np.where(b&(x==3),5,x))
    a=word(y);lagword=word(yl)
    k,h,c3,o3=cuts(a);l,lh,*_=cuts(lagword);rev,rh,*_=cuts(a[:,::-1])
    m=np.c_[np.ones(len(x)),x.mean(1)/3,y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    ac=repairs(a,k,h);lc=repairs(lagword,l,lh)
    out={}
    zero=np.zeros(len(k),int)
    def token(t,p,fix=0):
        return np.c_[t/W,p/W,np.broadcast_to(fix,t.shape)/(W*W),zero,zero]
    for name,val in dict(front=token(k,h,ac),nofix=token(k,h),lag=token(l,lh,lc),matched=token(k,np.where((l>0)&(l<=k),lh,0),np.where((l>0)&(l<=k),lc,0)),duration=token(k,zero),histogram=token(zero,zero),third=token(c3,zero),overlap=token(o3,zero),reverse=token(rev,rh)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,repairs_histogram=np.bincount(np.rint(mat["front"][ii,-3]*(W*W)).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
