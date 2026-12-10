"""H1-1039: strict relocation of a rolling price-band intersection."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-947-pre"
W=24
def cuts(states,phase):
    n=len(states);bits=np.zeros((n,3),int)
    first=np.zeros(n,int);repeat=first.copy();tri=first.copy();clash=first.copy()
    for k in range(states.shape[1]):
        edge=(k+phase)%3
        a,b=((0,1),(1,2),(0,2))[edge]
        x,y=states[:,k,a],states[:,k,b]
        good=(x!=0)&(y!=0)
        v=(x!=y).astype(int)
        bits[good,edge]|=1<<v[good]
        rep=np.any(bits==3,axis=1)
        con=np.all(bits>0,axis=1)&~rep&((np.sum(bits==2,axis=1)%2)==1)
        first[(first==0)&(rep|con)]=k+1
        repeat[(repeat==0)&rep]=k+1
        tri[(tri==0)&con]=k+1
        clash[(clash==0)&con]=k+1
    return tri,repeat,first
def check():
    check_midnight(1577836800)
    x=np.array([[[1,1,1],[1,1,1],[1,1,-1]],[[1,1,1],[1,1,1],[1,1,1]]])
    z=np.array(cuts(x,0))
    np.testing.assert_equal(z,np.array([[3,0],[0,0],[3,0]]))
    np.testing.assert_equal(cuts(-x,0),z)
    for i in range(1,4):np.testing.assert_equal(cuts(x[:,:i],0),np.where(z<=i,z,0))

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(W+5,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c=rows[j,0],rows[j,3]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)
    lc=np.log(c[valid]);lo=np.log(o[valid])
    x=np.sign(lc[:,6:]-lo[:,6:]).astype(int)
    y=np.sign(lc[:,6:]-lc[:,3:-3]).astype(int)
    z=np.sign(lc[:,6:]-lc[:,:-6]).astype(int)
    states=np.stack((x,y,z),axis=2)
    orig,q,r=cuts(states,0);alt,_,_=cuts(states,1);third,_,_=cuts(states,2)
    timing=np.stack((orig,alt,third),axis=1)
    timing=np.sort(np.where(timing>0,timing,W+1),axis=1)
    anyphase=np.where(timing[:,0]<=W,timing[:,0],0)
    f=np.where(timing[:,1]<=W,timing[:,1],0)
    m=np.c_[np.ones(len(x)),np.mean(x,1),np.mean(y,1),np.mean(z,1),
            np.mean(x==y,1),np.mean(y==z,1),np.mean(x==z,1)]
    def co(k):
        n=np.maximum(k,1);p=n-1;ii=np.arange(len(x))
        return np.c_[k/W,x.cumsum(1)[ii,p]/n,y.cumsum(1)[ii,p]/n,z.cumsum(1)[ii,p]/n]*(k>0)[:,None]
    v=co(f)
    arms=dict(front=v,repeat=co(q),either=co(r),shift=co(alt),original=co(orig),anyphase=co(anyphase),matched=co(orig*(f>0)),duration=v*np.array([1,0,0,0]),simple=np.zeros_like(v))
    out={}
    for name,a in arms.items():
        u=np.zeros((len(end),m.shape[1]+4));u[valid]=np.c_[m,a];out[name]=u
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
