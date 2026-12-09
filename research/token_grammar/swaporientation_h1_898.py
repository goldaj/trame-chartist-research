"""H1-898: first orientation robust to every adjacent transposition."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="123f9eac0629ded65a7f84c96aeeb7c4236d2d12"
def det(a,b):
    return a[...,0]*b[...,1]-a[...,1]*b[...,0]


def margins(x):
    n,w,c=x.shape
    v=det(x[:,:-1],x[:,1:])
    value=np.c_[np.zeros(n),v.cumsum(1)]
    signs=np.where(abs(value)>1e-12,np.sign(value),0)
    z=np.zeros((n,1,2))
    before=np.concatenate((z,x[:,:-2]),axis=1)
    after=np.concatenate((x[:,2:],z),axis=1)
    shift=x[:,1:]-x[:,:-1]
    end=det(before,shift)-2*v
    total=end-det(shift,after)
    exact=np.zeros_like(value);tail=exact.copy()
    for j in range(1,w):
        k=signs[:,j]
        consider=np.c_[value[:,j],value[:,j,None]+total[:,:j-1],value[:,j]+end[:,j-1]]
        exact[:,j]=(consider*k[:,None]).min(1)
        tail[:,j]=np.minimum(value[:,j]*k,(value[:,j]+end[:,j-1])*k)
    return value,signs,exact,tail


def glyph(x,step,mode):
    n,w,c=x.shape
    val,sg,all_,last=margins(x)
    margin=last if mode=="tail" else all_
    if mode=="first":
        hit=sg!=0
    else:
        robust=margin>1e-12
        hit=np.c_[np.zeros(n,bool),robust[:,1:]&~robust[:,:-1]&(sg[:,1:]*sg[:,:-1]>0)]
    hit[:,:4]=False
    j=hit.argmax(1);closed=hit.any(1);i=np.arange(n)
    v=x.cumsum(1)[i,j]/(j+1)[:,None]
    denom=j+1
    z=np.c_[closed,denom*step/30,sg[i,j],val[i,j]/denom,margin[i,j]/denom,v]
    z[~closed]=0
    return z


def check():
    x=np.array([[[1.,0.],[1.,0.],[1.,0.],[0.,1.],[0.,1.]]])
    z=glyph(x,1,"full")
    assert z[0,1]==5/30 and z[0,2]==1
    assert not glyph(x[:,:4],1,"full").any()
    np.testing.assert_array_equal(z,glyph(np.concatenate([x,[[[-1.,0.]]]],axis=1),1,"full"))
    a=np.random.default_rng(20261209).integers(-2,3,(12,10,2)).astype(float);v,s,m,_=margins(a)
    for j in range(1,10):
        w=a[:,:j+1].copy()
        vv=[v[:,j]]
        for k in range(j):
            w[:,[k,k+1]]=w[:,[k+1,k]]
            vv.append(det(w[:,:-1],w[:,1:]).sum(1))
            w[:,[k,k+1]]=w[:,[k+1,k]]
        np.testing.assert_array_equal(m[:,j],(np.stack(vv)*s[:,j]).min(0))


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    d=h-l
    active=(x[:,:,:,4].sum(2)>0)&(d>0)
    body=np.divide(c-o,d,out=np.zeros_like(d),where=active)
    wick=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),d,out=np.zeros_like(d),where=active)
    return np.stack((body,wick),axis=2)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,7)) for k in ("full","coarse","first","tail")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for k in ("full","first","tail"):mat[k][s]=glyph(u,1,k)
        mat["coarse"][s]=glyph(fields(z,5),5,"full")
    return mat,ok


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(mt,mx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_worst_orientation=float(np.median(v[hit,4])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
