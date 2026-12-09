"""H1-931: volume contradiction which survives removal of its largest bar."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="b8dbd747c5c62b975c546163755b143f3d1e6e57"

def glyph(b,v,step,mode):
    n,m=b.shape
    d=b*v;c=d.cumsum(1);w=v.cumsum(1);a=b.cumsum(1)
    g=np.zeros((n,9));ix=np.arange(n)
    def div(x,y):return np.divide(x,y,out=np.zeros_like(x),where=y>0)
    for j in range(4,m):
        u=a[:,j]/(j+1);p=div(c[:,j],w[:,j])
        k=abs(d[:,:j+1]).argmax(1)
        z=div(c[:,j]-d[ix,k],w[:,j]-v[ix,k])
        hit=(g[:,0]==0)&(u*p<0)&(abs(u)>=.05)&(abs(p)>=.05)
        if mode=="full":hit &= (u*z<0)&(abs(z)>=.05)
        v1=np.c_[np.ones(n),np.full(n,(j+2)*step/30),abs(u),u,p,z,
                    div(v[ix,k],w[:,j]),(k+1)/(j+1),np.sign(b[:,j])]
        g[hit]=v1[hit]
    return g

def check():
    b=np.array([[.8,.7,.6,-.6,-.6,1.]])
    w=np.array([[1.,1.,1.,12.,8.,1.]])
    k=glyph(b,w,1,"full")
    assert k[0,1]==6/30 and k[0,3]>0 and k[0,5]<-.05
    np.testing.assert_array_equal(k,glyph(b[:,:5],w[:,:5],1,"full"))
    np.testing.assert_allclose(k,glyph(b,17*w,1,"full"),atol=1e-14)
    v=np.ones_like(w);v[0,3]=20
    assert glyph(b,v,1,"any").any() and not glyph(b,v,1,"full").any()
    assert not glyph(b,np.ones_like(w),1,"full").any()

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,9)) for k in ("full","coarse","any","lag")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        def unpack(step):
            b=fields(z,step)[:,:,0];w=z[:,:,4].reshape(len(z),-1,step).sum(2)
            return b,w
        b,v=unpack(1)
        for k in ("full","any"):mat[k][s]=glyph(b[:,1:],v[:,1:],1,k)
        mat["lag"][s]=glyph(b[:,1:],v[:,:-1],1,"full")
        b,v=unpack(5)
        mat["coarse"][s]=glyph(b[:,1:],v[:,1:],5,"full")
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
                        median_abs_unweighted=float(np.median(v[hit,2])) if hit.any() else None,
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
