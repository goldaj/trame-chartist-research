"""D1-917: sign-neutral synchronization boundary."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-917-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=7

from research.trame_parallel.valid_synchrodirection import cuts as original,words
MIRROR=np.array([[1,2,0],[2,0,1],[0,0,2],[0,2,2],[0,1,2]])
def cuts(w):
    f=np.tile([0,1,2],(len(w),1));r=f.copy();k=np.arange(len(w))[:,None]
    stop=np.zeros((len(w),3),dtype=int)
    for i,step in enumerate(w.T,1):
        m=MIRROR[step]
        f=m[k,f];r=r[k,m]
        a=(f[:,0,None]==f[:,1:]).all(1);b=(r[:,0,None]==r[:,1:]).all(1)
        for j,q in enumerate((a&~b,b&~a,a&b)):
            stop[q&(stop[:,j]==0),j]=i
    return stop

def check():
    check_midnight(1577836800)
    w=np.array(np.unravel_index(np.arange(4**7),[4]*7)).T
    q=cuts(w)
    assert tuple((q>0).sum(0))==(2886,2886,3638)
    assert np.all((q==0)|(q>=3))
    np.testing.assert_array_equal(q,cuts(w^1))
    for k in range(1,8):np.testing.assert_array_equal(cuts(w[:,:k]),np.where(q<=k,q,0))


def coords(a,n):
    i=np.arange(len(a));k=np.maximum(n-1,0);d=np.maximum(n,1)
    up=(a==0)|(a==2);strong=(a==2)|(a==3)
    return np.c_[n/W,up.cumsum(1)[i,k]/d,strong.cumsum(1)[i,k]/d,(a==4).cumsum(1)[i,k]/d]*(n>0)[:,None]

def make(t,rows,end):
    a,ok=words(t,rows,end)
    f,r,b=cuts(a).T
    m=np.c_[np.ones(len(a)),*[np.mean(a==x,axis=1) for x in (0,1,2,3,4)]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,alt=coords(a,r),bilateral=coords(a,b),original=coords(a,original(a)[:,0]),duration=duration,simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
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
