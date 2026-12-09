"""H1-886: first capture of a previously assigned type."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="3870499b6188aa74ae1957cf893ed3eb623d22d8"
def glyph(b,w,ok,step,mode):
    n,k=b.shape
    out=np.zeros((n,6))
    for j in range(4,k):
        x=b[:,j-4:j]; y=w[:,j-4:j]
        xb=x==x[:,0,None];yw=y==y[:,0,None]
        # Both equivalence partitions must match and be exactly 2+2.
        other=(~xb).argmax(1)
        ix=np.arange(n)
        second=x[ix,other]; dest=y[ix,other]
        two=(xb.sum(1)==2)&(xb==yw).all(1)&((x==second[:,None])|xb).all(1)&((y==dest[:,None])|yw).all(1)
        src=b[:,j];target=w[:,j]
        known=(src==x[:,0])|(src==second)
        occupied=(target==y[:,0])|(target==dest)
        expected=np.where(src==x[:,0],y[:,0],dest)
        hit=(out[:,0]==0)&two&ok[:,j-4:j+1].all(1)
        if mode=="full":hit&=~known&occupied
        if mode=="any":hit&=~known
        if mode=="breach":hit&=known&(target!=expected)
        owner=np.where(occupied,np.where(target==y[:,0],x[:,0],second),0)
        rank=np.where(occupied,np.where(target==y[:,0],-.5,.5),0.)
        vals=np.c_[np.ones(n),np.full(n,(j+1)*step/30),src,target,owner,rank]
        out[hit]=vals[hit]
    return out


def check():
    x=np.array([[-1,0,-1,0,1]])
    y=np.array([[1,-1,1,-1,-1]])
    z=glyph(x,y,np.ones_like(x,bool),1,"full")
    assert z.tolist()==[[1.,5/30,1.,-1.,0.,.5]]
    q=y.copy();q[0,-1]=0
    assert not glyph(x,q,np.ones_like(x,bool),1,"full").any()
    assert glyph(x,q,np.ones_like(x,bool),1,"any")[0,0]==1
    assert not glyph(x,y,np.array([[1,1,1,0,1]],bool),1,"full").any()
    b=np.c_[x,[1.],[-1.]];w=np.c_[y,[1.],[0.]]
    np.testing.assert_array_equal(z,glyph(b,w,np.ones_like(b,bool),1,"full"))


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    d=h-l
    active=(x[:,:,:,4].sum(2)>0)&(d>0)
    body=np.divide(c-o,d,out=np.zeros_like(d),where=active)
    wick=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),d,out=np.zeros_like(d),where=active)
    ternary=lambda v: np.where(v>1/3,1,np.where(v<-1/3,-1,0))
    return ternary(body),ternary(wick),active


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","any","breach")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,w,u=fields(z,1)
        for k in ("full","any","breach"): mat[k][s]=glyph(p,w,u,1,k)
        p,w,u=fields(z,5)
        mat["coarse"][s]=glyph(p,w,u,5,"full")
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
                        median_capture_rank=float(np.median(v[hit,5])) if hit.any() else None,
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
