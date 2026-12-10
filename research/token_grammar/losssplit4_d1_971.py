"""D1-971: disjoint sets of optimal L1 and minimax segmentations."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1070-loss-split-4-pre"
W=18
C=24
def cost(x):
    k=x.sum(2);le=x.cumsum(2);med=(2*le[:,:,:-1]<k[:,:,None]).sum(2)
    # Compute extrema directly to include singleton and missing-middle histograms.
    lo=np.argmax(x>0,axis=2)
    hi=x.shape[2]-1-np.argmax((x>0)[:,:,::-1],axis=2)
    return (np.abs(np.arange(x.shape[2])-med[:,:,None])*x).sum(2),hi-lo
def cuts(w,levels):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy();d=z.copy()
    h=np.stack([(w==i).cumsum(1) for i in range(levels)],axis=2)
    f=np.zeros((n,w.shape[1],4),int)
    for j in range(8,w.shape[1]+1):
        left=h[:,2:j-3,:];right=h[:,j-1,None,:]-left
        x,ex=cost(left);y,ey=cost(right);tot=x+y;rad=np.maximum(ex,ey)
        pp=tot==tot.min(1)[:,None];qq=rad==rad.min(1)[:,None]
        different=~(pp&qq).any(1);unique=(pp.sum(1)==1)&(qq.sum(1)==1)
        p0=np.argmax(pp,axis=1);q0=np.argmax(qq,axis=1)
        pivot=p0!=q0
        a[(a==0)&different]=j;b[(b==0)&different&unique]=j
        c[(c==0)&pivot]=j;d[(d==0)&(qq.sum(1)<qq.shape[1])]=j
        f[:,j-1]=np.c_[p0+3,q0+3,pp.sum(1),qq.sum(1)]
    return a,b,c,d,f
def check():
    w=np.array([[int(k) for k in s] for s in ["000011112","000110112"]])
    a,b,c,d,z=cuts(w,3)
    np.testing.assert_equal(cuts(w,4)[:4],[a,b,c,d])
    np.testing.assert_equal(a,[0,9]);np.testing.assert_equal(b,[0,9])
    np.testing.assert_equal(cuts(2-w,3)[:4],[a,b,c,d])
    for end in range(1,len(w.T)+1):
        q=np.array([a,b,c,d]);np.testing.assert_equal(cuts(w[:,:end],3)[:4],np.where(q<=end,q,0))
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
    lo,hi=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    w3=(r[:,C:]>lo[:,None]).astype(int)+(r[:,C:]>hi[:,None]).astype(int)
    q=np.quantile(r[:,:C],[.25,.5,.75],axis=1)
    w=sum((r[:,C:]>thr[:,None]).astype(int) for thr in q)
    a,b,c,d,f=cuts(w,4);prior,_,_,_,fp=cuts(w3,3);ii=np.arange(len(w))
    # Common histogram stays ternary for every arm: only frontier/token changes.
    m=np.c_[np.ones(len(w)),*[np.mean(w3==i,axis=1) for i in range(3)],np.mean(w3[:,1:]!=w3[:,:-1],axis=1)]
    def co(k,g=f,x=w,scale=3):
        n=np.maximum(k,1);j=n-1
        return np.c_[k/W,x[ii,j]/scale,g[ii,j,0]/n,g[ii,j,1]/n,(g[ii,j,2]-g[ii,j,3])/n]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a),unique=co(b),first_pivot_diff=co(c),ternary=co(prior,fp,w3,2),range_decides=co(d),matched=co(c*active),duration=co(a)*np.array([1,0,0,0,0]),histogram=co(a)*0).items():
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
