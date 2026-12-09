"""D1-778: swapped external volume concentration despite central closes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="7e6ee874a8a5a0f963df83ba544b105ccf8af85d"
def dominant(a,b,total):
    lo=np.divide(a,total,out=np.zeros_like(total),where=total>0)
    hi=np.divide(b,total,out=np.zeros_like(total),where=total>0)
    return (hi>.5).astype(int)-(lo>.5).astype(int),np.maximum(lo,hi)


def token(lo,hi,total,center,mode):
    # Shape day × hour × quarter. No edge traverses two different reference hours.
    side,share=dominant(lo,hi,total)
    aa=side[:,:,:-1];bb=side[:,:,1:]
    hit=(aa*bb==1) if mode=="same" else (aa*bb==-1)
    if mode!="plain":hit&=center[:,:,:-1]&center[:,:,1:]
    n,h,_=aa.shape
    f=hit.reshape(n,-1)
    j=f.argmax(1);live=f.any(1);r=np.arange(n)
    minute=(j//3)*60+(j%3+2)*15
    a=share[:,:,:-1].reshape(n,-1)
    b=share[:,:,1:].reshape(n,-1)
    out=np.c_[live,minute/240,bb.reshape(n,-1)[r,j],a[r,j]-.5,b[r,j]-.5]
    out[~live]=0
    return out


def check():
    lo=np.array([[[6.,1.,0.,0.]]]);hi=np.array([[[1.,6.,0.,0.]]])
    total=np.ones((1,1,4))*10
    center=np.ones((1,1,4),bool)
    z=token(lo,hi,total,center,"full")
    assert z[0,0]==1 and z[0,1]==30/240 and z[0,2]==1
    assert not token(lo,hi,total,center,"same").any()
    center[0,0,1]=False
    assert not token(lo,hi,total,center,"full").any()
    assert token(lo,hi,total,center,"plain").any()
    center[0,0,1]=True
    lo[0,0,2]=8;hi[0,0,3]=8
    np.testing.assert_array_equal(z,token(lo,hi,total,center,"full"))
    hi[0,0,1]=5;lo[0,0,2]=0
    assert not token(lo,hi,total,center,"full").any()


def parts(x,step):
    x=x.reshape(-1,5,4,15//step,step,5)
    low=x[:,:-1,:,:,:,2].min((2,3,4));high=x[:,:-1,:,:,:,1].max((2,3,4))
    a=low+(high-low)*.25;b=low+(high-low)*.75
    c=x[:,1:,:,:,-1,3]
    v=x[:,1:,:,:,:,4].sum(4)
    pa=(v*(c<a[:,:,None,None])).sum(3)
    pb=(v*(c>b[:,:,None,None])).sum(3)
    total=v.sum(3)
    total=np.where(high[:,:,None]>low[:,:,None],total,0.)
    last=c[:,:,:,-1]
    central=(last>=a[:,:,None])&(last<=b[:,:,None])
    return pa,pb,total,central


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","plain","same")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(299,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=parts(x0,1);v=parts(x0,5)
        for k,r,mode in (("full",u,"full"),("plain",u,"plain"),("same",u,"same"),("coarse",v,"full")):
            hits[k][s]=token(*r,mode)
    return hits,valid

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(240*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_minutes=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
