"""D1-783: opposite count and volume CDF directions on an anchored grid."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="e9810f2cb70ebf5f7bc6f9066c4c61354d0b3677"
def score(c,v,valid,mode):
    if mode=="middle":
        c=c[:,:,1:2];v=v[:,:,1:2]
    tol=1e-12
    cp=(c>=-tol).all(2)&(c>tol).any(2)
    cn=(c<=tol).all(2)&(c<-tol).any(2)
    vp=(v>=-tol).all(2)&(v>tol).any(2)
    vn=(v<=tol).all(2)&(v<-tol).any(2)
    hit=valid&((cp&vp)|(cn&vn)) if mode=="same" else valid&((cp&vn)|(cn&vp))
    sel=hit.argmax(1);closed=hit.any(1);r=np.arange(len(c))
    z=np.c_[closed,(sel+1)/6,np.where(cp[r,sel],-1,1),c.mean(2)[r,sel],v.mean(2)[r,sel]]
    z[~closed]=0
    return z


def check():
    c=np.array([[[-.1,-.2,0.],[-.2,0.,-.1]]])
    v=np.array([[[0.,.2,.1],[.2,.1,.2]]])
    g=np.ones((1,2),bool)
    a=score(c,v,g,"full")
    assert a[0,0]==1 and a[0,1]==1/6 and a[0,2]==1
    np.testing.assert_array_equal(a,score(c[:,:1],v[:,:1],g[:,:1],"full"))
    x=c[:,:1].copy();x[0,0,2]=.1
    assert not score(x,v[:,:1],g[:,:1],"full").any()
    assert score(x,v[:,:1],g[:,:1],"middle").any()


def parts(x,step):
    z=x.reshape(-1,7,2,30//step,step,5)
    low=z[:,:-1,:,:,:,2].min((2,3,4));high=z[:,:-1,:,:,:,1].max((2,3,4))
    threshold=low[:,:,None]+(high-low)[:,:,None]*np.array([.25,.5,.75])
    cl=z[:,1:,:,:,-1,3];vol=z[:,1:,:,:,:,4].sum(4)
    active=vol>0
    n=active.sum(3);s=vol.sum(3)
    seen=cl[...,None]<=threshold[:,:,None,None,:]
    u=(seen&active[...,None]).sum(3)/np.maximum(n[...,None],1)
    v=(seen*vol[...,None]).sum(3)/np.maximum(s[...,None],1e-14)
    return u[:,:,1]-u[:,:,0],v[:,:,1]-v[:,:,0],(n>=3).all(2)&(high>low)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","middle","same")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(419,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=parts(x0,1);v=parts(x0,5)
        for k,r,mode in (("full",u,"full"),("middle",u,"middle"),("same",u,"same"),("coarse",v,"full")):
            hits[k][s]=score(*r,mode)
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
        counts[name]=int(closed.sum());age[name]=float(360*np.mean(qx[sel,1][closed])) if closed.any() else None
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
