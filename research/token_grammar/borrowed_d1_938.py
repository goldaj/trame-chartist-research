"""D1-938: causal borrowed quorum."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-938-freeze"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=18
def boundaries(w):
    # The negative symbol is a restart, not a simultaneous syllable.
    n=len(w);u=np.zeros(n,int);v=u.copy();a=u.copy();b=u.copy();c=u.copy()
    for k,j in enumerate(w.T,1):
        m=j>=0
        u[~m]=0;v[~m]=0
        u+=m & (j>=2);v+=m & (j%2==1)
        a[(a==0)&(u==2)&(v==3)]=k
        b[(b==0)&(u==3)&(v==2)]=k
        c[(c==0)&(u>=2)&(v>=2)&(u+v>=5)]=k
    return a,b,c
def check():
    check_midnight(1577836800)
    w=np.array([[3,2,2,1,1,2],[3,2,1,1,2,2]])
    expect=np.array([[0,4],[4,0],[4,4]])
    np.testing.assert_equal(boundaries(w),expect)
    for k in range(1,7):np.testing.assert_equal(boundaries(w[:,:k]),np.where(expect<=k,expect,0))
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(2*W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    x=rows[j,0];y=rows[j,3];v=rows[j,4]
    ok=(t[j]==grid).all(axis=1)&(x>0).all(axis=1)&(y>0).all(axis=1)&(v>0).all(axis=1)
    ok&=np.isfinite(x).all(axis=1)&np.isfinite(y).all(axis=1)&np.isfinite(v).all(axis=1)
    b=np.log(y[ok,1:]/x[ok,1:]);d=np.diff(np.log(v[ok]),axis=1)
    raw=np.where((b==0)|(d==0),-1,2*(b>0)+(d>0))
    p,w=raw[:,:W],raw[:,W:]
    a0,_,_=boundaries(p)
    ii=np.arange(len(w))
    swap=(a0>0)&(p[ii,np.maximum(a0-1,0)]>=2)
    a,z,r=boundaries(w)
    f=np.where(swap,z,a);inv=np.where(swap,a,z)
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(4)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k):
        j=np.maximum(k-1,0);d=np.maximum(k,1)
        return np.c_[k/W,(w>=2).cumsum(axis=1)[ii,j]/d,((w>=0)&(w%2==1)).cumsum(axis=1)[ii,j]/d,(w>=0).cumsum(axis=1)[ii,j]/d]*(k>0)[:,None]
    x=co(f)
    data=dict(front=x,fixed_a=co(a),fixed_b=co(z),soft=co(r),matched=co(r*(f>0)),invert=co(inv),duration=x*np.array([1,0,0,0]),simple=np.zeros_like(x))
    out={}
    for name,v in data.items():
        z=np.zeros((len(end),m.shape[1]+4));z[ok]=np.c_[m,v];out[name]=z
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
