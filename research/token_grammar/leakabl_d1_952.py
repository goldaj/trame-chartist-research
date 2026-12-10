"""H1-1041: free-cancellation boundaries on minute price/volume."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-952-pre"
W=24
def path(w):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();sign=z.copy()
    f=z.copy();g=z.copy();out=[];true=z.astype(bool);other=true.copy()
    for j,k in enumerate(w.T,1):
        a=np.sign(a)*(3*np.abs(a)//4)+8*k
        b=np.sign(b)*(np.abs(b)//4)+8*k
        sign+=k
        x,y,c=np.sign(a),np.sign(b),np.sign(sign)
        true|=x*y>0;other|=c*k>0
        f[(f==0)&true&(x*y<0)]=j;g[(g==0)&other&(c*k<0)]=j
        out.append(np.c_[a,b,x-y])
    return f,g,np.stack(out,1)
def check():
    check_midnight(1577836800)
    w=np.array([[-1,-1,0,1],[-1,0,-1,1],[0,0,0,0]])
    a,b,_=path(w)
    np.testing.assert_equal(a,[0,4,0]);np.testing.assert_equal(b,[4,4,0])
    x,y,v=path(-w);np.testing.assert_equal(x,a);np.testing.assert_equal(y,b);np.testing.assert_equal(v,-path(w)[2])
    for l in range(1,5):
        e,f,_=path(w[:,:l])
        np.testing.assert_equal(e,np.where(a<=l,a,0));np.testing.assert_equal(f,np.where(b<=l,b,0))
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    w=np.where(v[valid]>0,np.sign(c[valid]-o[valid]),0).astype(int)
    f,g,states=path(w)
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in (-1,0,1)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k):
        a=np.arange(len(w));j=np.maximum(k-1,0)
        return np.c_[k/W,states[a,j,0]/32,states[a,j,1]/16,states[a,j,2]/2]*(k>0)[:,None]
    x=co(f); fixed=co(np.full(len(w),W))
    sx=x.copy();sx[:,2]=0.5*np.sign(sx[:,2])
    sfix=fixed.copy();sfix[:,2]=0.5*np.sign(sfix[:,2])
    arms=dict(front=sx,original=x,fast_removed=x*np.array([1,1,0,1]),terminal_sign=sfix,terminal_sign_matched=sfix*(f>0)[:,None],simple_sign=co(g),matched=co(g*(f>0)),fixed=fixed,matched_fixed=fixed*(f>0)[:,None],
              duration=x*np.array([1,0,0,0]),simple=np.zeros_like(x))
    out={}
    for name,value in arms.items():
        z=np.zeros((len(end),m.shape[1]+4));z[valid]=np.c_[m,value];out[name]=z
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
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
