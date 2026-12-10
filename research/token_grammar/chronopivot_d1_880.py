"""D1-880 opposing chronological centres."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.valid_midnight_marker import check_midnight

def centres(body,mass):
    index=np.arange(1,body.shape[1]+1)
    def tot(m):
        a=(mass*m).cumsum(axis=1)
        b=(mass*m*index).cumsum(axis=1)
        return np.divide(b,a,out=np.zeros_like(b),where=a>0),a>0
    p,x=tot(body>0)
    n,y=tot(body<0)
    return np.where(x&y,p-n,0.)

def describe(a,b):
    s=np.sign(np.round(a,10));v=np.sign(np.round(b,10))
    agree=(s==v)&(s!=0)
    closed=agree[:,:-1]&(s[:,1:]*v[:,1:]<0)
    j=1+closed.argmax(1);hit=closed.any(1)
    idx=np.arange(len(a))
    dt=(np.arange(a.shape[1])[None,:]<j[:,None])
    seconds=np.c_[(j+1)/24.,s[idx,j],(a[idx,j]-b[idx,j])/24.,(agree&dt).sum(1)/24.]
    return seconds*hit[:,None],hit

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o;v=p[:,:,4]
    a=centres(body,abs(body));b=centres(body,v)
    u=centres(body,np.ones_like(v));r=centres(body,np.roll(v,5,axis=1))
    vnet=(v*np.sign(body)).sum(1)
    common=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.1),np.tanh(abs(body).sum(1)/.1),
                 a[:,-1]/24.,b[:,-1]/24.,u[:,-1]/24.,np.divide(vnet,np.maximum(v.sum(1),1e-12))]
    main,active=describe(a,b)
    return dict(front=np.c_[common,main],simple=np.c_[common,np.zeros_like(main)],
                equal=np.c_[common,describe(a,u)[0]],rotated=np.c_[common,describe(a,r)[0]]),ok,active

def check():
    check_midnight(1577836800)
    b=np.array([[.4,-1.,2.,-3.]])
    v=np.array([[.01,2.,5.,.01]])
    x=centres(b,abs(b));y=centres(b,v)
    assert x[0,2]>0 and y[0,2]>0 and x[0,3]<0<y[0,3]
    assert describe(x,y)[1][0]
    assert not describe(x[:,:3],y[:,:3])[1][0]
    np.testing.assert_allclose(y,centres(b,10*v),atol=1e-12)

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
    pack=dict(pivot_days=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
