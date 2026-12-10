"""H1-950 strict separable-permutation crossing of normalized body and volume."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def signature(x,y):
    n,w=x.shape
    time=np.zeros(n,int);kind=np.zeros(n,int)
    for k in range(3,w):
        for h in combinations(range(k),3):
            q=(*h,k)
            u=x[:,q];v=y[:,q]
            order=np.argsort(u,axis=1);u=np.take_along_axis(u,order,axis=1)
            v=np.take_along_axis(v,order,axis=1)
            valid=(time==0)&(np.diff(u,axis=1)>0).all(1)
            a,b,c,d=v.T
            s=valid&(c<a)&(a<d)&(d<b)
            t=valid&(b<d)&(d<a)&(a<c)
            time[s|t]=k+1;kind[s]=1;kind[t]=-1
    concord=np.zeros(n)
    num=np.zeros(n,int)
    for i,j in combinations(range(w),2):
        inc=(time==0)|(time>j)
        concord+=inc*(np.sign(x[:,i]-x[:,j])*np.sign(y[:,i]-y[:,j]))
        num+=inc
    return np.column_stack([time/8,kind,concord/num])

def make(ts,rows,end):
    n=len(end); mat={k:np.zeros((n,3)) for k in ("tear","age","lag","fixed")};ok=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(8,-1,-1)
        ix=np.minimum(np.searchsorted(ts,grid),len(ts)-1);p=rows[ix]
        o=p[:,1:,0]; c=p[:,1:,3]
        ok[s]=(ts[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(o>0).all(1)&(c>0).all(1)&(p[:,:,4]>=0).all(1)
        with np.errstate(divide="ignore",invalid="ignore"):
            x=np.where((o>0)&(c>0),abs(np.log(c/o)),0.)
        v=p[:,1:,4]
        z=signature(x,v);mat["tear"][s]=z
        z=z.copy();z[:,1]=0;mat["age"][s]=z
        mat["lag"][s]=signature(x,p[:,:-1,4])
        z=signature(np.zeros(x.shape),v);z[:,0]=1
        z[:,2]=sum(np.sign(x[:,i]-x[:,j])*np.sign(v[:,i]-v[:,j]) for i,j in combinations(range(8),2))/28
        mat["fixed"][s]=z
    return mat,ok

def run(out):
    x=np.arange(4)[None,:]
    y=np.array([[2,4,1,3]])
    assert np.array_equal(signature(x,y),signature(np.c_[x,999],np.c_[y,99]))
    assert signature(x,y)[0,1]==1 and signature(x,np.array([[2,4,2,3]]))[0,0]==0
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
    mat,complete=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    both=(mat["tear"][:,0]>0)&(mat["lag"][:,0]>0)
    mat["tear_matched"]=mat["tear"]
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        if name in ("tear_matched","lag"):has&=both
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("tear_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
