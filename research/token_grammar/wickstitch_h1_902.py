"""H1-902: wick-only stitching of disconnected body regions."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="29cd7d7554052a564625afd6973ff9914f0f0725"
def regions(lo,hi,active):
    key=np.where(active,lo,np.inf)
    order=np.argsort(key,axis=1,kind="stable")
    l=np.take_along_axis(key,order,axis=1)
    finite=np.isfinite(l)
    u=np.where(finite,np.take_along_axis(hi,order,axis=1),-np.inf)
    right=np.maximum.accumulate(u,axis=1)
    start=finite & (l>np.c_[np.full(len(l),-np.inf),right[:,:-1]])
    stop=finite & np.c_[start[:,1:]|~finite[:,1:],np.ones(len(l),bool)]
    j=np.maximum.accumulate(np.where(start,np.arange(l.shape[1]),0),axis=1)
    return np.take_along_axis(l,j,axis=1),right,stop


def glyph(z,step,mode):
    o,h,l,c,v=z.transpose(2,0,1)
    a=np.minimum(o,c);b=np.maximum(o,c)
    used=v>0
    out=np.zeros((len(z),6))
    for j in range(3,z.shape[1]):
        if mode=="individual":
            lo,hi,ok=a[:,:j],b[:,:j],used[:,:j]
        else:
            lo,hi,ok=regions(a[:,:j],b[:,:j],used[:,:j])
        npick=((lo<=h[:,j,None])&(hi>=l[:,j,None])&ok).sum(1)
        nbody=((lo<=b[:,j,None])&(hi>=a[:,j,None])&ok).sum(1)
        hit=(nbody>=2) if mode=="body" else (npick>=2)&(nbody<=1)
        hit&=used[:,j]&(out[:,0]==0)&(h[:,j]>l[:,j])
        d=h[hit,j]-l[hit,j]
        out[hit]=np.c_[np.ones(hit.sum()),np.full(hit.sum(),(j+1)*step/30),
                       npick[hit]/j,nbody[hit]/j,
                       (c[hit,j]-o[hit,j])/d,
                       (a[hit,j]-l[hit,j]-(h[hit,j]-b[hit,j]))/d]
    return out


def check():
    x=np.array([[[0,2,0,2,1],[1,3,1,3,1],[5,6,5,6,1],[3,3,0,3,1],[5,6,1,6,1]]],float)
    assert glyph(x,1,"individual")[0,1]==4/30
    assert not glyph(x[:,:4],1,"full").any()
    z=glyph(x,1,"full")
    assert z[0,1]==5/30 and z[0,2]==.5 and z[0,3]==.25
    np.testing.assert_array_equal(z,glyph(np.concatenate([x,x[:,:1]],axis=1),1,"full"))
    rng=np.random.default_rng(20261209)
    l=rng.integers(-20,25,(100,12));u=l+rng.integers(0,8,(100,12));mask=rng.integers(0,2,(100,12))>0
    a,b,k=regions(l,u,mask)
    for i in range(len(l)):
        ref=[]
        for lo,hi in sorted(zip(l[i,mask[i]],u[i,mask[i]])):
            if ref and lo<=ref[-1][1]:ref[-1]=(ref[-1][0],max(hi,ref[-1][1]))
            else:ref.append((lo,hi))
        assert list(zip(a[i,k[i]],b[i,k[i]]))==ref


def fields(x,step):
    q=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    return np.stack((q[:,:,0,0],q[:,:,:,1].max(2),q[:,:,:,2].min(2),q[:,:,-1,3],q[:,:,:,4].sum(2)),axis=2)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","individual","body")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for k in ("full","individual","body"):mat[k][s]=glyph(u,1,k)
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
                        median_body_ratio=float(np.median(v[hit,4])) if hit.any() else None,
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
