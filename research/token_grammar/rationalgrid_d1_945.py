"""H1-1039: strict relocation of a rolling price-band intersection."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-945-pre"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=20
def branches(v,n,k=4):
    a=np.zeros(len(v),int);b=np.ones(len(v),int);c=b.copy();d=b.copy()
    code=a.copy();live=np.ones(len(v),bool);root=a.copy()
    for i in range(k):
        u=a+c;w=b+d
        z=np.sign(v*w-n*u)
        if i==0:root=z.copy()
        code=4*code+np.where(live,z+2,0)
        live&=z!=0
        lo=live&(z<0);hi=live&(z>0)
        c[lo]=u[lo];d[lo]=w[lo];a[hi]=u[hi];b[hi]=w[hi]
    return root,code

def flat(v,n):
    a=16*v
    return np.sign(2*v-n),2*(a//n)+(a%n!=0)

def cuts(w,grid=branches):
    n=len(w);c1=np.ones(n,int);c2=c1.copy()
    ready=np.zeros(n,bool);f=np.zeros(n,int);root=f.copy();weak=f.copy();ready2=ready.copy()
    for j in range(1,w.shape[1]+1):
        a=w[:,j-1];c1+=a//2;c2+=a%2
        x,y=grid(c1,j+2);z,s=grid(c2,j+2)
        root[(root==0)&(x!=z)]=j
        if j<3:continue
        same=(x==z)&(x!=0);eq=y==s
        # Coarse comparator: equal quartile becomes unequal without crossing one half.
        simple=(4*c1//(j+2))==(4*c2//(j+2))
        f[(f==0)&same&ready&~eq]=j;weak[(weak==0)&same&ready2&~simple]=j
        ready=same&eq;ready2=same&simple
    return f,root,weak

def check():
    check_midnight(1577836800)
    w=np.array([[0,0,0,1,0],[0,0,1,0,0]])
    z=np.array(cuts(w))
    assert tuple(z[0])==(4,0) and tuple(z[1])==(0,0)
    np.testing.assert_equal(np.array(cuts(3-w))[:2],z[:2])
    for k in range(1,6):np.testing.assert_equal(cuts(w[:,:k]),np.where(z<=k,z,0))

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    a=c[valid,1:]>o[valid,1:];b=np.diff(v[valid],axis=1)>0
    w=2*a+b;orig,q,r=cuts(w);f,_,_=cuts(w,flat)
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(4)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k):
        n=np.maximum(k,1);pos=n-1;ii=np.arange(len(w))
        return np.c_[k/W,(a.cumsum(1)[ii,pos]-b.cumsum(1)[ii,pos])/n,a.cumsum(1)[ii,pos]/n,b.cumsum(1)[ii,pos]/n]*(k>0)[:,None]
    x=co(f)
    arms=dict(front=x,root=co(q),mediant=co(orig),matched=co(orig*(f>0)),quart=co(r),duration=x*np.array([1,0,0,0]),simple=np.zeros_like(x))
    out={}
    for name,val in arms.items():
        z=np.zeros((len(end),m.shape[1]+4));z[valid]=np.c_[m,val];out[name]=z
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
