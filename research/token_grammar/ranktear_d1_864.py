"""D1-864 strict separable-permutation crossing of normalized body and volume."""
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

def make_days(t,p,end):
    ds=t[t%tr.DAY==0]
    ii=np.minimum(np.searchsorted(t,ds[:,None]+3600*np.arange(24)),len(t)-1)
    ix=np.minimum(np.searchsorted(ds,end[:,None]-tr.DAY*np.arange(9,0,-1)),len(ds)-1)
    g=(t[ii]==ds[:,None]+3600*np.arange(24)).all(1)&np.isfinite(p[ii]).all((1,2))
    op=p[ii[:,0],0][ix];cl=p[ii[:,-1],3][ix];vol=p[ii][:,:,4].sum(1)[ix]
    ok=g[ix].all(1)&(ds[ix]==end[:,None]-tr.DAY*np.arange(9,0,-1)).all(1)&(op>0).all(1)&(cl>0).all(1)&(vol>=0).all(1)
    with np.errstate(divide="ignore",invalid="ignore"):
        x=np.where((op[:,1:]>0)&(cl[:,1:]>0),abs(np.log(cl[:,1:]/op[:,1:])),0.)
    v=vol[:,1:];z=signature(x,v)
    simple=z.copy();simple[:,1]=0
    lag=signature(x,vol[:,:-1])
    fixed=np.column_stack([np.ones(len(x)),np.zeros(len(x)),
      sum(np.sign(x[:,i]-x[:,j])*np.sign(v[:,i]-v[:,j]) for i,j in combinations(range(8),2))/28])
    return {"tear":z,"age":simple,"lag":lag,"fixed":fixed},ok

def run(out):
    x=np.arange(4)[None,:]
    y=np.array([[2,4,1,3]])
    assert np.array_equal(signature(x,y),signature(np.c_[x,999],np.c_[y,99]))
    assert signature(x,y)[0,1]==1 and signature(x,np.array([[2,4,2,3]]))[0,0]==0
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
    mat,complete=make_days(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
