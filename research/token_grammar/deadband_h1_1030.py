"""H1-1030: one-basis-point comparison dead band."""
import json,sys
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1030-freeze"
W=12
def boundaries(w,tol=0):
    sign=np.sign(w); val=np.abs(w)
    r=np.zeros(len(w));seen=np.zeros(len(w),bool); seen_count=seen.copy()
    rank=np.zeros(len(w),int); count=rank.copy()
    for i in range(w.shape[1]):
        a=sign[:,i]
        delta=val[:,i,None]-val[:,:i]
        inc=np.sign(delta)*(np.abs(delta)>tol)*a[:,None]*(sign[:,:i]==-a[:,None])
        r+=inc.sum(axis=1)
        k=i+1
        rank[(rank==0)&seen&(r==0)&(a!=0)&(k>=4)]=k
        c=sign[:,:k].sum(axis=1)
        count[(count==0)&seen_count&(c==0)&(a!=0)&(k>=4)]=k
        seen|=r!=0
        seen_count|=c!=0
    return rank,count

def check():
    a=np.array([[.002,.003,-.00195,-.00295]])
    assert boundaries(a)[0][0]==0 and boundaries(a,.0001)[0][0]==4
    w=np.array([[2,3,-1,-4,5,-7],[2,3,-4,-7,-1,5]])
    u,v=boundaries(w)
    assert tuple(u)==(4,0)
    np.testing.assert_equal(boundaries(-w), (u,v))
    for k in range(1,7):np.testing.assert_equal(boundaries(w[:,:k]),np.where(np.array([u,v])<=k,[u,v],0))

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    x=rows[j,0];y=rows[j,3]
    ok=(t[j]==grid).all(axis=1)&(x>0).all(axis=1)&(y>0).all(axis=1)&np.isfinite(x).all(axis=1)&np.isfinite(y).all(axis=1)
    b=np.log(y[ok]/x[ok])
    w=np.where(np.abs(b)>.001,b,0)
    f,_=boundaries(w,.0001);r,_=boundaries(w);q,_=boundaries(np.rint(w/.0001)*.0001);both=(f>0)&(r>0)
    m=np.c_[np.ones(len(w)),(w<0).mean(axis=1),(w>0).mean(axis=1),np.sign(w[:,-1]),(np.sign(w[:,1:])!=np.sign(w[:,:-1])).mean(axis=1)]
    def co(k):
        a=np.arange(len(w));j=np.maximum(k-1,0);d=np.maximum(k,1)
        return np.c_[k/W,np.sign(w).cumsum(axis=1)[a,j]/d,(w>0).cumsum(axis=1)[a,j]/d,(w==0).cumsum(axis=1)[a,j]/d]*(k>0)[:,None]
    x=co(f)
    data=dict(front=x,raw=co(r),quantized=co(q),matched_front=co(f*both),matched_raw=co(r*both),duration=x*np.array([1,0,0,0]),simple=np.zeros_like(x))
    out={}
    for name,v in data.items():
        z=np.zeros((len(end),m.shape[1]+4));z[ok]=np.c_[m,v];out[name]=z
    return out,ok,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
