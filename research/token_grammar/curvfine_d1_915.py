"""D1-915: time-aware curvature surviving any single omission."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-915-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=7

def both(x,t):
    d=np.diff(x,axis=1)
    w=np.diff(t)
    change=d[:,1:]*w[:-1]-d[:,:-1]*w[1:]
    return (change>0).any(1)&(change<0).any(1)

def cuts(a):
    x=np.c_[np.zeros(len(a),dtype=int),a.cumsum(1)]
    f=np.zeros((len(a),3),dtype=int)
    for k in range(4,x.shape[1]+1):
        times=np.arange(k);v=x[:,:k]
        plain=both(v,times)
        real=plain.copy();fake=plain.copy()
        for skip in range(1,k-1):
            ii=times[times!=skip]
            real&=both(v[:,ii],ii)
            fake&=both(v[:,ii],times[:-1])
        for j,q in enumerate((real,fake,plain)):
            f[(f[:,j]==0)&q,j]=k
    return f

def check():
    check_midnight(1577836800)
    w=np.array(np.unravel_index(np.arange(3**6),[3]*6)).T-1
    r=cuts(w)
    assert (r[:,0]!=r[:,1]).any() and ((r[:,0]>0)&(r[:,2]<r[:,0])).any()
    np.testing.assert_array_equal(r,cuts(-w))
    for k in range(4,8):np.testing.assert_array_equal(cuts(w[:,:k-1]),np.where(r<=k,r,0))

def words(t,h,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=h[ix,3]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all(1)&(p>0).all(1)
    a=np.rint(np.diff(np.log(p[ok]),axis=1)*10000).astype(int)
    return a,ok

def coords(a,n):
    i=np.arange(len(a));k=np.maximum(n-2,0);d=np.maximum(n-1,1)
    return np.c_[n/W,np.tanh(a.cumsum(1)[i,k]/(5*d)),np.tanh(np.abs(a).cumsum(1)[i,k]/(5*d)),(a>0).cumsum(1)[i,k]/d]*(n>0)[:,None]

def make(t,rows,end):
    a,ok=words(t,rows,end);f,r,q=cuts(a).T
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.tanh(a.mean(1)/5),np.tanh(abs(a).mean(1)/5)]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,alt=coords(a,r),plain=coords(a,q),duration=duration,simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
    return out,ok,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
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
