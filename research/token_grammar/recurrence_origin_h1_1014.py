"""H1-1014: origin-neutral incompatible next-letter supports."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="H1-1014-local-freeze"
W=7

from research.token_grammar.recurrence_h1_1013 import cuts as single
def flags(a):
    w=a+1;z=np.zeros(a.shape,bool)
    aa=np.arange(9)%3;bb=np.arange(9)//3
    lin=np.ones((len(a),9),bool);aff=lin.copy()
    for k in range(3,a.shape[1]+1):
        x,y,v=[w[:,j,None] for j in (k-2,k-3,k-1)]
        lin&=(aa*x+bb*y)%3==v
        aff&=(aa*y+bb)%3==v
        l=(aa*v+bb*x)%3;g=(aa*x+bb)%3
        both=lin.any(1)&aff.any(1);hit=np.zeros(len(a),bool)
        for q in range(3):hit|=(lin&(l==q)).any(1)&(aff&(g==q)).any(1)
        z[:,k-1]=both&~hit
    return z
def cuts(a):
    f=np.stack([flags((a+1+j)%3-1) for j in range(3)],axis=0)
    m=f.sum(0)>=2
    first=lambda a:(a.argmax(1)+1)*a.any(1)
    return np.c_[first(m),first(f[0]),first(flags(-a))]
def check():
    w=np.array(np.unravel_index(np.arange(3**7),[3]*7)).T-1
    r=cuts(w);a,b,c=r.T
    assert (a>0).sum()==486 and (b!=c).sum()==648
    np.testing.assert_array_equal(b,single(w)[:,0])
    for s in (-1,1):
        for j in range(3):np.testing.assert_array_equal(a,cuts((s*(w+1)+j)%3-1)[:,0])

def words(t,h,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=h[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    b=np.log(p[ok,:,3]/p[ok,:,0])
    return np.where(np.abs(b)>.001,np.sign(b),0).astype(int),ok
def coords(a,n):
    i=np.arange(len(a));k=np.maximum(n-1,0);d=np.maximum(n,1)
    return np.c_[n/W,a.cumsum(1)[i,k]/d,(a==0).cumsum(1)[i,k]/d,(a>0).cumsum(1)[i,k]/d]*(n>0)[:,None]
def make(t,rows,end):
    a,ok=words(t,rows,end)
    f,r,b=cuts(a).T
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.mean(a[:,1:]!=a[:,:-1],1),a[:,-1]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,original=coords(a,r),mirror_original=coords(a,b),duration=duration,simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
    return out,ok,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
