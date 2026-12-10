"""D1-982: equal counts but incompatible slopes of two mechanical words."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-982-rotation-rate-conflict-pre"
W=12
C=24
U=27720
def bounds(w):
    n,k=w.shape;s=np.c_[np.zeros(n,int),w.cumsum(1)]
    lo=np.zeros(n,int);hi=np.full(n,U,int);o=np.empty((n,k,3),int)
    for j in range(1,k+1):
        p=s[:,j,None]-s[:,:j];q=U//np.arange(j,0,-1)
        lo=np.maximum(lo,((p-1)*q).max(1));hi=np.minimum(hi,((p+1)*q).min(1))
        o[:,j-1]=np.c_[lo,hi,s[:,j]]
    return o
def cuts(x,y):
    n,k=x.shape;q=np.arange(k);q[:k-k%2]^=1
    a=bounds(x);b=bounds(y);rot=bounds(y[:,q])
    for j in range(1,k+1,2):rot[:,j-1]=bounds(np.c_[y[:,q[:j-1]],y[:,j-1]])[:,-1]
    def comp(b):
        va=(a[:,:,1]>a[:,:,0])&(b[:,:,1]>b[:,:,0])
        gap=np.maximum(a[:,:,0],b[:,:,0])-np.minimum(a[:,:,1],b[:,:,1])
        eq=a[:,:,2]==b[:,:,2]
        delta=(a[:,:,0]+a[:,:,1]-b[:,:,0]-b[:,:,1])/(2*U)
        f=np.stack([gap/U,delta,(a[:,:,1]-a[:,:,0])/U,(b[:,:,1]-b[:,:,0])/U],axis=2)
        return va&(gap>=0)&eq,va&(gap>=0),va&eq,f
    exact,free,eq,f=comp(b);rr,rf,re,g=comp(rot)
    first=lambda t:np.where(t.any(1),t.argmax(1)+1,0)
    return first(exact),first(free),first(eq),first(rr),first(~((a[:,:,1]>a[:,:,0])&(b[:,:,1]>b[:,:,0]))),f,g
def check():
    x=np.array([[int(k) for k in "00100100"]]*2)
    y=np.array([[int(k) for k in s] for s in ["10000001","00100100"]])
    full=cuts(x,y);np.testing.assert_equal(full[0],[8,0]);np.testing.assert_equal(full[1],[6,0])
    q=np.stack(full[:5])
    for end in range(1,9):
        np.testing.assert_equal(cuts(x[:,:end],y[:,:end])[:5],np.where(q<=end,q,0))
    np.testing.assert_equal(bounds(x)[0,7,:2],[U//4,3*U//8])
    np.testing.assert_equal(bounds(y)[0,7,:2],[U//8,U//6])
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
    x=(r[:,C:]>np.median(r[:,:C],axis=1)[:,None]).astype(int)
    y=(v[valid,C:]>np.median(v[valid,:C],axis=1)[:,None]).astype(int)
    a,b,c,d,e,f,g=cuts(x,y);ii=np.arange(len(x))
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    def co(k,source=f,mode="full"):
        j=np.maximum(k,1)-1
        u=source[ii,j].copy()
        if mode=="plain":u[:,:]=0
        if mode=="duration":u[:,:]=0
        return np.c_[k/W,u]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a),free=co(b),count_only=co(c,mode="plain"),rotated=co(d,g),matched=co(a,g),single_no_clock=co(e,mode="plain"),duration=co(a,mode="duration"),histogram=co(a)*0).items():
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
