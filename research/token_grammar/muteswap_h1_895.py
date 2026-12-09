"""H1-895: same directional phrase with a different neutral type."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="d124797ff25e6d9c4e12e288b33269aaadaa3bed"
def glyph(letters,wick,vol,amp,step,mode):
    n,w=letters.shape
    out=np.zeros((n,7))
    for j in range(5,w):
        a,b,c,d,e,f=letters[:,j-5:j+1].T
        candidate=(out[:,0]==0)&(abs(a)==1)&(c==-a)&(d==a)&(f==c)&(b>=2)&(e>=2)
        if mode=="full":candidate &= b!=e
        elif mode=="same":candidate &= b==e
        tic=[j-5,j-3,j-2,j]
        meanwick=wick[:,tic].mean(1)
        amplitudes=amp[:,tic].mean(1)
        x,y=vol[:,tic[:2]].sum(1),vol[:,tic[2:]].sum(1)
        contrast=np.divide(y-x,x+y,out=np.zeros(n),where=x+y>0)
        gap=(b==3)*amp[:,j-4]+(e==3)*amp[:,j-1]
        gap/=np.maximum((b==3).astype(int)+(e==3).astype(int),1)
        rel=np.divide(gap,gap+amplitudes,out=np.zeros(n),where=gap+amplitudes>0)
        z=np.c_[np.ones(n),np.full(n,(j+1)*step/30),a,np.sign(e-b),meanwick,contrast,rel]
        out[candidate]=z[candidate]
    return out


def check():
    x=np.array([[1,2,-1,1,3,-1]])
    u=np.array([[1.,0.,1.,1.,1.,1.]])
    z=glyph(x,u,u,u,1,"full")
    assert z.tolist()==[[1.,6/30,1.,1.,1.,0.,.5]]
    assert not glyph(x,u,u,u,1,"same").any()
    assert not glyph(x[:,:5],u[:,:5],u[:,:5],u[:,:5],1,"full").any()
    np.testing.assert_array_equal(z,glyph(np.c_[x,[1]],np.c_[u,[2.]],np.c_[u,[2.]],np.c_[u,[2.]],1,"full"))
    a=x.copy();a[0,4]=2
    assert not glyph(a,u,u,u,1,"full").any()
    assert glyph(a,u,u,u,1,"same")[0,0]==1


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    d=h-l;v=x[:,:,:,4].sum(2)
    wick=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),d,out=np.zeros_like(d),where=d>0)
    return np.where(v==0,2,np.where(c==o,3,np.sign(c-o))),wick,v,d


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,7)) for k in ("full","coarse","any","same")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u=fields(z,1)
        for k in ("full","any","same"):mat[k][s]=glyph(*u,1,k)
        mat["coarse"][s]=glyph(*fields(z,5),5,"full")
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
                        median_volume_contrast=float(np.median(v[hit,5])) if hit.any() else None,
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
