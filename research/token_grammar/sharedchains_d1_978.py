"""D1-978: first joint chain cover larger than both marginal covers."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-978-shared-chains-pre"
W=12
C=24
BITS=np.array([1,2,4,8])
ALLOWED=[14,12,10,0]
SUB=np.array([sum(1<<j for j in range(16) if j&a==j) for a in ALLOWED])
SIZE=np.array([sum(1<<j for j in range(16) if int(j).bit_count()==k) for k in range(1,5)])
def widths(x,y):
    n=len(x);p=np.ones(n,int);r=[];seenx=np.zeros(n,bool);seeny=seenx.copy();dx=seenx.copy();dy=seenx.copy()
    for i in range(x.shape[1]):
        a=x[:,i];b=y[:,i];z=a+2*b
        p|=(p&SUB[z])<<BITS[z]
        dx|=seenx&(a==0);dy|=seeny&(b==0);seenx|=a>0;seeny|=b>0
        both=((p[:,None]&SIZE[None,:])>0).sum(1)
        r.append(np.c_[dx.astype(int)+1,dy.astype(int)+1,both])
    return np.stack(r,axis=1)
def cuts(x,y):
    n=len(x);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy();d=z.copy()
    w=widths(x,y);f=np.zeros_like(w)
    for k in range(1,x.shape[1]+1):
        ih=np.arange(k);m=k-k%2;ih[:m]^=1
        f[:,k-1]=widths(x[:,:k],y[:,ih])[:,-1]
        q=w[:,k-1];g=f[:,k-1]
        for s,z in [(a,q[:,2]>q[:,:2].max(1)),(b,g[:,2]>g[:,:2].max(1)),(c,q[:,2]>2),(d,q[:,:2].max(1)>1)]:
            s[(s==0)&z]=k
    return a,b,c,d,w,f
def check():
    x=np.array([[1,0,0],[1,0,0]]);y=np.array([[0,1,0],[1,0,0]])
    a,b,c,d,f,g=cuts(x,y);np.testing.assert_equal(a,[3,0])
    x=np.c_[x,[1,1],[1,0]];y=np.c_[y,[1,0],[0,0]];q=np.stack(cuts(x,y)[:4])
    for end in range(1,6):
        np.testing.assert_equal(cuts(x[:,:end],y[:,:end])[:4],np.where(q<=end,q,0))
    n=6;un=np.arange(4**n)[:,None]>>np.arange(0,2*n,2);x=un&1;y=(un>>1)&1
    w=widths(x,y)[:,-1,2];b=np.zeros(len(x),int)
    for i in range(1,1<<n):
        ix=[j for j in range(n) if (i>>j)&1];live=np.ones(len(x),bool)
        for jj,j in enumerate(ix):
            for k in ix[jj+1:]:
                live&=~((x[:,j]<=x[:,k])&(y[:,j]<=y[:,k]))
        b=np.maximum(b,live*len(ix))
    np.testing.assert_equal(w,b)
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
    a,b,c,d,f,g=cuts(x,y);ii=np.arange(len(x))
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    def co(k,source=f,mode="full"):
        j=np.maximum(k,1)-1
        w=source[ii,j]/4;gap=w[:,2]-w[:,:2].max(1)
        u=np.c_[w,gap]
        if mode=="margin":u[:,2:]=0
        if mode=="duration":u[:,:]=0
        return np.c_[k/W,u]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a),rotated=co(b,g),matched=co(a,g),joint_only=co(c),margins=co(a,mode="margin"),marginal_front=co(d,mode="margin"),duration=co(a,mode="duration"),histogram=co(a)*0).items():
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
