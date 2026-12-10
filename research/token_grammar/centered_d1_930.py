"""D1-930: return centered in price-time and causal dead-parse fallback."""
import json,sys
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-930-local-freeze"
W=12
@lru_cache(None)
def possible(k,s,m,n,center):
    if k==W:return False
    for z in (-1,0,1):
        ss=s+z;mm=m+(k+1)*z if center else 0;nn=min(n+(z!=0),4)
        if (z!=0 and ss==0 and mm==0 and nn==4) or possible(k+1,ss,mm,nn,center):
            return True
    return False

def parse(w,center,stop=None):
    s=m=n=0
    for k,x in enumerate(w,1):
        x=int(x)
        s+=x;m+=k*x if center else 0;n+=x!=0
        if x and n>=4 and s==m==0:return k,1
        if not possible(k,s,m,min(n,4),center):return k,-1
        if k==stop:return k,0
    return len(w),0

def check():
    check_midnight(1577836800)
    assert parse([1,-1,-1,1],True)==(4,1)
    assert parse([1,-1,1,-1],True)==(4,0)
    assert parse([1]*12,True)==parse([1]*4,True)
    assert parse([1]*12,True)[1]==-1

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    px=rows[j,3]
    ok=(t[j]==grid).all(axis=1)&np.isfinite(px).all(axis=1)&(px>0).all(axis=1)
    ret=np.diff(np.log(px[ok]),axis=1)
    w=np.where(np.abs(ret)>.001,np.sign(ret),0).astype(np.int8)
    z=np.array([parse(a,True) for a in w],int)
    u=np.array([parse(a,False) for a in w],int)
    f=np.array([parse(a,True,8) for a in w],int)
    f[:,0]=8
    marginal=np.c_[np.ones(len(w)),(w<0).mean(axis=1),(w>0).mean(axis=1),(w[:,1:]!=w[:,:-1]).mean(axis=1),w[:,-1]]
    def coords(y):
        k,s=y.T
        return np.c_[k/W,s,(w.cumsum(axis=1)[np.arange(len(w)),k-1])/W,((w!=0).cumsum(axis=1)[np.arange(len(w)),k-1])/W]
    a=coords(z)
    data=dict(front=a,ordinary=coords(u),fixed=coords(f),duration=a*np.array([1,0,0,0]),simple=np.zeros_like(a))
    out={}
    for key,v in data.items():
        b=np.zeros((len(end),marginal.shape[1]+4));b[ok]=np.c_[marginal,v];out[key]=b
    mask=np.zeros(len(end),bool);mask[ok]=z[:,1]==1
    return out,ok,mask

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
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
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
