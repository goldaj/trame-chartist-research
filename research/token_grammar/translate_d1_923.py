"""D1-923: contextual bijections."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-923-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=5

from itertools import permutations
P=np.array(list(permutations(range(3))))
M=np.array([[sum(1<<j for j in range(6) if P[j,x]==y) for y in range(3)] for x in range(3)])
def cuts(a,b,q):
    n=len(a);i=np.arange(n);glob=np.full(n,63);loc=np.full((n,2),63);cnt=np.zeros((n,2),int)
    z=np.zeros((n,2),dtype=int)
    for k in range(a.shape[1]):
        m=M[a[:,k],b[:,k]];glob&=m
        loc[i,q[:,k]]&=m;cnt[i,q[:,k]]+=1
        g=(glob==0)&(k>=3)
        f=g&(loc!=0).all(1)&(cnt>=2).all(1)
        for j,r in enumerate((f,g)):z[(z[:,j]==0)&r,j]=k+1
    return z
def check():
    check_midnight(1577836800)
    w=np.array(np.unravel_index(np.arange(9**5),[9]*5)).T
    q=np.broadcast_to(np.arange(5)%2,w.shape);r=cuts(w//3,w%3,q)
    assert tuple((r>0).sum(0))==(14220,57600)
    for k in (4,5):np.testing.assert_equal(cuts(w[:,:k]//3,w[:,:k]%3,q[:,:k]),np.where(r<=k,r,0))
def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    p=p[ok];o,h,l,c=np.log(p[:,1:,:4]).transpose(2,0,1);v=p[:,:,4]
    sign=lambda x,h:np.where(abs(x)>h,np.sign(x),0).astype(int)+1
    a=sign(c-o,.001);m=np.maximum(v[:,1:],v[:,:-1])
    b=sign(np.divide(np.diff(v,axis=1),m,out=np.zeros_like(m),where=m>0),.05)
    q=((h-np.maximum(o,c))<(np.minimum(o,c)-l)).astype(int)
    f,r=cuts(a,b,q).T;u=cuts(a,b,np.broadcast_to(np.arange(W)%2,a.shape))[:,0]
    base=np.c_[np.ones(len(a)),(a==0).mean(1),(a==2).mean(1),(b==0).mean(1),(b==2).mean(1),q.mean(1)]
    def co(n):
        i=np.arange(len(a));k=np.maximum(n-1,0);d=np.maximum(n,1)
        return np.c_[n/W,(a-1).cumsum(1)[i,k]/d,(b-1).cumsum(1)[i,k]/d,q.cumsum(1)[i,k]/d]*(n>0)[:,None]
    dur=co(f);dur[:,1:]=0
    data=dict(front=co(f),alt=co(u),global_conflict=co(r),matched=co(r*(f>0)),duration=dur,simple=np.zeros_like(dur))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),base.shape[1]+4));w[ok]=np.c_[base,v];out[k]=w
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
        mon=has[ii];counts[name]=int(mon.sum())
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
