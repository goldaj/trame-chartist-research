"""H1-1041: free-cancellation boundaries on minute price/volume."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-954-pre"
W=24
def cuts(w):
    n=len(w);z=np.zeros(n,int);mass=z.copy();pos=z.copy();moment=z.copy()
    counts=np.zeros((n,2*W+1),np.int16)
    one=z.copy();some=z.copy();amb=z.copy();seq=[]
    for j,k in enumerate(w.T,1):
        mass+=k;pos+=k>0;moment+=j*k
        for m in range(1,j):
            y=w[:,m-1];plus=(k==1)&(y==-1);minus=(k==-1)&(y==1)
            counts[plus,W+j-m]+=1;counts[minus,W+m-j]+=1
        hits=counts[np.arange(n),np.clip(moment+W,0,2*W)]
        fits=(mass==0)&(moment!=0)&(pos>=2)&(np.abs(moment)<W)
        hits=np.where(fits,hits,0)
        one[(one==0)&(hits==1)]=j;some[(some==0)&(hits>0)]=j;amb[(amb==0)&(hits>1)]=j
        seq.append(np.c_[moment,hits])
    return one,some,amb,np.stack(seq,1)
def check():
    check_midnight(1577836800)
    w=np.array([[-1,-1,1,1,1,-1,-1,1],[-1,1,0,0,0,0,0,0]])
    a=np.array(cuts(w)[:3])
    np.testing.assert_equal(a,[[8,0],[6,0],[6,0]])
    np.testing.assert_equal(cuts(-w)[:3],a)
    for k in range(1,9):np.testing.assert_equal(cuts(w[:,:k])[:3],np.where(a<=k,a,0))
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
    a,b,c,z=cuts(w);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in (-1,0,1)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k):
        n=np.maximum(k,1);j=n-1
        return np.c_[k/W,z[ii,j,0]/W,z[ii,j,1]/W,(w>0).cumsum(1)[ii,j]/n]*(k>0)[:,None]
    x=co(a)
    mid=np.zeros(len(w));orient=mid.copy()
    for i in np.flatnonzero(a):
        l=int(a[i]);m0=int(z[i,l-1,0]);u=w[i,:l]
        pos=(np.flatnonzero(u>0)+1).tolist();neg=set((np.flatnonzero(u<0)+1).tolist())
        pair=[s0 for s0 in pos if s0-m0 in neg];assert len(pair)==1
        mid[i]=(2*pair[0]-m0-(l+1))/(l-1)
        orient[i]=mid[i]*np.sign(m0)
    active=(a>0)
    out={}
    for name,val in dict(front=np.c_[x,mid],baseline=np.c_[x,mid*0],oriented=np.c_[x,orient],early_late=np.c_[x,np.sign(mid)],anypair=np.c_[co(b),mid*0],matched=np.c_[co(b*active),mid*0]).items():
        y=np.zeros((len(end),m.shape[1]+5));y[valid]=np.c_[m,val];out[name]=y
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
