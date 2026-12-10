"""D1-960: incompatible greedy threshold boundaries with equal length bags."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1059-antipodal-dwell-pre"
W=18
def partition(w,rev=False):
    n,L=w.shape; s=np.zeros(n,int); st=s.copy(); cut=np.zeros((n,L-1),bool)
    for k,j in enumerate(range(L-1,-1,-1) if rev else range(L)):
        s+=w[:,j]; st+=1
        e=np.abs(s)==2
        if k<L-1:cut[:,j-1 if rev else j]=e
        s[e]=0;st[e]=0
    d=np.zeros((n,L),np.int8);prev=np.zeros(n,int)
    for j in range(1,L+1):
        m=cut[:,j-1] if j<L else np.ones(n,bool)
        d[m,j-1]=j-prev[m];prev[m]=j
    return cut,d,st
def assess(w):
    ca,da,ra=partition(w);cb,db,rb=partition(w,True)
    eq=(np.sort(da,axis=1)==np.sort(db,axis=1)).all(1)&ca.any(1)&cb.any(1)
    diff=(ca!=cb).sum(1)
    return eq,diff,ra,rb,ca.sum(1)
def cuts(w):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy();same=z.copy()
    info=np.zeros((n,w.shape[1],4),int)
    for j in range(4,w.shape[1]+1):
        eq,d,ra,rb,nb=assess(w[:,:j]);no=(ra==0)&(rb==0)
        a[(a==0)&eq&(d>0)&no]=j
        b[(b==0)&eq&(d>0)]=j
        c[(c==0)&eq]=j
        same[(same==0)&eq&no]=j
        info[:,j-1,:]=np.c_[d,ra,rb,nb]
    return a,b,c,same,info
def dwell(w):
    ca,_,ra=partition(w);cb,_,rb=partition(w,True)
    clean=(ra==0)&(rb==0)
    curve=(ca.astype(int)-cb.astype(int)).cumsum(1)
    assert np.all((curve[clean]>=0)&(curve[clean]<=1))
    run=np.zeros(len(w),int);peak=run.copy()
    for c in curve.T:
        run=np.where(c==1,run+1,0);peak=np.maximum(peak,run)
    mass=curve.sum(1);last=(curve*np.arange(1,w.shape[1])).sum(1)
    return np.c_[mass,peak,last]*(clean[:,None])
def check():
    w=2*np.array([[int(k) for k in s] for s in ["000100","000000"]])-1
    a,b,c,d,info=cuts(w)
    np.testing.assert_equal(a,[6,0]);np.testing.assert_equal(b,[6,5])
    np.testing.assert_equal(cuts(-w)[:4],[a,b,c,d])
    for k in range(1,len(w.T)+1):
        s=np.array([a,b,c,d]);np.testing.assert_equal(cuts(w[:,:k])[:4],np.where(s<=k,s,0))
    assert np.array_equal(assess(w)[0],assess(w[:,::-1])[0])
    np.testing.assert_equal(dwell(w),[[2,2,5],[0,0,0]])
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
    a,b,c,d,f=cuts(w);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in (-1,0,1)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k):
        n=np.maximum(k,1);j=n-1
        return np.c_[k/W,w[ii,j],f[ii,j,0]/n,f[ii,j,3]/n,(f[ii,j,1]-f[ii,j,2])/n]*(k>0)[:,None]
    active=a>0
    out={}
    g=a.copy()
    dw=np.zeros((len(w),3))
    for k in range(4,W+1):
        m0=g==k
        if m0.any():dw[m0]=dwell(w[m0,:k])
    norm=np.maximum(g,1)
    val0=co(a)
    shaped=np.c_[val0[:,:2],dw[:,0]/norm,dw[:,1]/norm,dw[:,2]/np.maximum(dw[:,0],1)/norm]
    for name,val in dict(front=shaped,original=val0,meanonly=shaped*np.array([1,1,1,0,0]),maxonly=shaped*np.array([1,1,0,1,0]),duration=val0*np.array([1,0,0,0,0]),histogram=val0*0).items():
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
