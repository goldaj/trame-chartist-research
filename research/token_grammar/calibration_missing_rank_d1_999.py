"""D1-999: the unseen source rank at involution failure."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-999-calibration-missing-rank-pre"
W=8
C=24
def cuts(x,y):
    lut=np.zeros((4,4),int)
    for i,p in enumerate(((1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1))):
        for j,k in enumerate(p):lut[j+1,k]|=1<<i
    M=np.bitwise_and.accumulate(lut[x,y],axis=1)
    def first(w):
        return np.where(w.any(1),w.argmax(1)+1,0)
    k=first((M==8)|(M==16)); exact=first(M==0)
    unique=first((M!=0)&((M&(M-1))==0))
    cyc=first(((M==8)|(M==16))&(np.maximum.accumulate(x,axis=1)==3)&(np.minimum.accumulate(x,axis=1)==1)&np.maximum.accumulate(x==2,axis=1))
    v=M[np.arange(len(x)),np.maximum(k,1)-1]
    sig=np.where(k>0,np.where(v==8,1,-1),0)
    return k,sig,exact,unique,cyc

def missing(x,k):
    mask=np.bitwise_or.accumulate(1<<(x-1),axis=1)[np.arange(len(x)),np.maximum(k,1)-1]
    result=np.array([0,0,0,3,0,2,1,0])[mask]
    assert np.all(result[k>0]>0)
    return np.where(k>0,result,0)

def check():
    words=1+((np.arange(729)[:,None]//(3**np.arange(6)))%3).astype(np.int8)
    bins=np.zeros(7,int); labels=np.zeros(4,int)
    for w in np.array_split(words,9):
        x=np.repeat(w,729,axis=0);y=np.tile(words,(len(w),1))
        k,_,_,_,_=cuts(x,y)
        bins+=np.bincount(k,minlength=7)
        labels+=np.bincount(missing(x,k),minlength=4)
    np.testing.assert_equal(labels,[442869,29524,29524,29524])
    np.testing.assert_equal(bins,[442869,0,78732,8748,972,108,12])

def rank(r):
    u,v=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    return 3-(r[:,C:]>u[:,None]).astype(np.int8)-(r[:,C:]>v[:,None]).astype(np.int8)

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
    x=rank(v[valid]);y=rank(r)
    u,w=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    ylag=3-(r[:,C-1:-1]>u[:,None]).astype(np.int8)-(r[:,C-1:-1]>w[:,None]).astype(np.int8)
    a,s,conflict,unique,cyc=cuts(x,y)
    b,twin,*_=cuts(x,ylag)
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(k,sig,miss=0):
        label=np.broadcast_to(miss,k.shape)
        return np.c_[k/W,sig,label==1,label==2,label==3]
    for name,val in dict(front=token(a,s,missing(x,a)),signonly=token(a,s),lag=token(b,twin,missing(x,b)),matched=token(a,np.where((b>0)&(b<=a),twin,0),np.where((b>0)&(b<=a),missing(x,b),0)),duration=token(a,0*s),histogram=token(0*a,0*s),conflict=token(conflict,0*s),unique=token(unique,0*s),cycle=token(cyc,0*s)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
