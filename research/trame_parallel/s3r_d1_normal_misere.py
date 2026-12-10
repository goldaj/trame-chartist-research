"""D1-986: normal versus misere on the same prefix game graph."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-986-normal-misere-pre"
W=10
C=24
def cuts(z):
    n,w=z.shape
    # Legal forward jumps depend only on an observed prefix.
    edges=np.zeros((n,w,3),bool)
    for d in (1,2,3):
        q=z[:,:-d]^z[:,d:]
        edges[:,:-d,d-1]=(q==1)|(q==2)
    a=np.zeros(n,int);winner=np.zeros(n,int); simple=np.zeros(n,int);side=np.zeros(n,int)
    agreed=np.zeros(n,bool)
    for k in range(2,w+1):
        nv=np.zeros((n,k),bool);mv=np.ones((n,k),bool)
        for i in range(k-2,-1,-1):
            movable=np.zeros(n,bool); mw=np.zeros(n,bool)
            for d in range(1,min(3,k-1-i)+1):
                e=edges[:,i,d-1];movable|=e
                nv[:,i]|=e&~nv[:,i+d];mw|=e&~mv[:,i+d]
            mv[:,i]=~movable|mw
        active=edges[:,0,:min(k-1,3)].any(1)
        dis=active&(nv[:,0]!=mv[:,0])
        b=dis&(simple==0)
        simple[b]=k;side[b]=np.where(nv[b,0],1,-1)
        b=dis&agreed&(a==0)
        a[b]=k;winner[b]=np.where(nv[b,0],1,-1)
        agreed|=active&~dis
    return a,winner,simple,side

def check():
    table=np.array([[(v>>(2*j))&3 for j in range(7)] for v in range(16384)],dtype=np.int8)
    k,s,*_=cuts(table)
    np.testing.assert_equal(np.bincount(k),[16128,0,0,0,0,0,0,256])
    assert (s==-1).sum()==0
    q=np.array([[1,0,0,0,1,0,0],[1,0,0,0,0,1,0]],dtype=np.int8)
    np.testing.assert_equal(cuts(q)[0],[0,7])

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
    med=np.median(r[:,:C],axis=1)[:,None]
    x=(v[valid,C:]>np.median(v[valid,:C],axis=1)[:,None]).astype(int)
    y=(r[:,C:]>med).astype(int)
    ylag=(r[:,C-1:-1]>med).astype(int)
    a,s,k,vote=cuts(2*x+y);b,twin,_,_=cuts(2*x+ylag)
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(k,sig):
        zero=np.zeros(len(k))
        return np.c_[k/W,sig,zero,zero,zero]
    for name,val in dict(front=token(a,s),lag=token(b,twin),matched=token(a,np.where((b>0)&(b<=a),twin,0)),duration=token(a,0*s),histogram=token(0*a,0*s),simple=token(k,vote)).items():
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
