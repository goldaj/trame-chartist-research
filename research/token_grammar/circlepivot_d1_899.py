"""D1-899: first return to a two-point support of the minimal enclosing circle."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-899-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=24

def geometry(p):
    u,v=np.triu_indices(p.shape[1],1)
    delta=p[:,u]-p[:,v]
    d=(delta*delta).sum(2)
    ix=d.argmax(1);m=np.arange(len(p));dd=d[m,ix]
    a=p[m,u[ix]][:,None,:];b=p[m,v[ix]][:,None,:]
    two=((p-a)*(p-b)).sum(2).max(1)<=0
    return np.where(dd==0,1,np.where(two,2,3)),dd

def parse(x,y):
    p=np.stack((x,y),axis=2).astype(np.int16).cumsum(1,dtype=np.int16)
    p=np.concatenate([np.zeros((len(p),1,2),dtype=np.int16),p],axis=1)
    prev=np.ones(len(p),dtype=int);old=np.zeros(len(p),dtype=int)
    out=np.zeros((len(p),3,4))
    for k in range(1,p.shape[1]):
        z,d=geometry(p[:,:k+1])
        new=(prev==3)&(z==2)
        expand=(prev==3)&(d>old)
        triangle=(prev==2)&(z==3)
        f=np.c_[np.full(len(p),k/W),np.sqrt(d)/(np.sqrt(2)*W),p[:,k,0]/W,p[:,k,1]/W]
        for j,gate in enumerate((new,expand,triangle)):
            good=gate&(out[:,j,0]==0);out[good,j]=f[good]
        prev,old=z,d
    return out

def check():
    check_midnight(1577836800)
    p=np.array([[[0,0],[4,0],[2,3],[7,0]]],dtype=np.int16)
    assert geometry(p[:,:3])[0][0]==3 and geometry(p)[0][0]==2
    w=np.array([[[0,1],[-1,1],[0,-1],[-1,-1],[-1,0],[0,0],[1,-1],[-1,-1]]])
    x,y=w[:,:,0],w[:,:,1];a=parse(x,y)
    assert a[0,0,0]==5/W
    np.testing.assert_array_equal(parse(x[:,:5],y[:,:5])[:,0],a[:,0])
    np.testing.assert_array_equal(parse(-x,y)[:,:,:2],a[:,:,:2])

def discretize(v,e):
    return (v>e).astype(np.int16)-(v<-e).astype(np.int16)

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W+1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=(c-o)[:,2:];vol=np.where(np.isfinite(p[:,:,4])&(p[:,:,4]>=0),p[:,:,4],0.)
    big=np.maximum(vol[:,:-1],vol[:,1:])
    change=np.divide(np.diff(vol,axis=1),big,out=np.zeros_like(big),where=big>0)
    x=discretize(body,.0015); y=discretize(change[:,1:],.05);lag=discretize(change[:,:-1],.05)
    out=[]
    for start in range(0,len(x),4096):
        sl=slice(start,start+4096);a=parse(x[sl],y[sl]);b=parse(x[sl],lag[sl])
        out.append(np.concatenate([a,b[:,:1]],axis=1))
    f=np.concatenate(out)
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),
            x.mean(1),y.mean(1),(x*y).mean(1),abs(x).mean(1),abs(y).mean(1)]
    duration=f[:,0].copy();duration[:,1:]=0
    return dict(front=np.c_[m,f[:,0]],expand=np.c_[m,f[:,1]],triangle=np.c_[m,f[:,2]],lag=np.c_[m,f[:,3]],duration=np.c_[m,duration],simple=np.c_[m,np.zeros_like(duration)]),ok,f[:,0,0]>0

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
