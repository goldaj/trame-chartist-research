"""H1-915: no directional half-plane after erasing any single vector."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="9fcc750c744c52e8421b0a4818009e9d5041da67"
def minside(x):
    a=x[:,:,0];b=x[:,:,1]
    n,m=a.shape
    d=a[:,:,None]*b[:,None,:]-b[:,:,None]*a[:,None,:]
    active=np.maximum(abs(a),abs(b))>1e-12
    nz=(d>1e-12).cumsum(2,dtype=np.int16)
    pn=(d< -1e-12).cumsum(2,dtype=np.int16)
    result=np.zeros((n,m),int)
    for j in range(m):
        q=active[:,:j+1]
        l=np.minimum(nz[:,:j+1,j],pn[:,:j+1,j])
        result[:,j]=np.where(q.any(1),np.where(q,l,m).min(1),0)
    return result,active


def glyph(x,step,mode):
    k,active=minside(x);n,w,c=x.shape
    k0=np.minimum((x>1e-12).cumsum(1),(x< -1e-12).cumsum(1)).min(2)
    if mode=="full":hit=k>=2
    elif mode=="first":hit=k>=1
    else:hit=k0>=2
    j=hit.argmax(1);closed=hit.any(1);i=np.arange(n)
    m=np.maximum(active.cumsum(1)[i,j],1)
    average=x.cumsum(1)[i,j]/m[:,None]
    amp=abs(x).sum(2).cumsum(1)[i,j]/m
    z=np.c_[closed,(j+1)*step/30,k[i,j]/m,m/(j+1),average,amp]
    z[~closed]=0
    return z


def check():
    x=np.array([[[1.,0.],[0.,1.],[-1.,0.],[0.,-1.]]*2])
    z=glyph(x,1,"full")
    assert glyph(x,1,"first")[0,1]==4/30
    assert z[0,1]==8/30 and not glyph(x[:,:7],1,"full").any()
    np.testing.assert_array_equal(z,glyph(np.concatenate([x,x[:,:1]],1),1,"full"))
    a=np.array([[[3.,-1.],[-1.,3.],[2.,1.]]*2])
    assert glyph(a,1,"axis").any() and not glyph(a,1,"first").any()
    rng=np.random.default_rng(20261209)
    y=rng.integers(-2,3,(70,8,2))
    min_,_=minside(y)
    for j in range(3,y.shape[1]):
        k=j+1
        exact=np.ones(len(y),bool)
        for i in range(k):
            x=np.delete(y[:,:k],i,axis=1)
            exact&=minside(x)[0][:,-1]>0
        np.testing.assert_array_equal(exact,min_[:,j]>=2)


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
    n=len(end); mat={k:np.zeros((n,7)) for k in ("full","coarse","first","axis")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for k in ("full","first","axis"):mat[k][s]=glyph(u,1,k)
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
                        median_side_fraction=float(np.median(v[hit,2])) if hit.any() else None,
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
