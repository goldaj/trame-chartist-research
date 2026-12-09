"""H1-870: strict inside entry into the price-activity triangle."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="a4b38fabed2ff0e451b50526d63c44817b66faa6"
def glyph(p,v,step,mode="full"):
    n,w=p.shape
    out=np.zeros((n,5))
    active=v>0
    logv=np.log(np.where(active,v,1.))
    x0=p[:,:3].min(1);y0=logv[:,:3].min(1)
    sx=np.ptp(p[:,:3],axis=1);sy=np.ptp(logv[:,:3],axis=1)
    px=(p-x0[:,None])/np.where(sx>0,sx,1)[:,None]
    vy=(logv-y0[:,None])/np.where(sy>0,sy,1)[:,None]
    a,b,c=px[:,:3].T;f,g,h=vy[:,:3].T
    det=(b-a)*(h-f)-(c-a)*(g-f)
    valid=active[:,:3].all(1)&(abs(det)>1e-10)
    norm=np.where(valid,det,1.)
    for j in range(3,w):
        k=j-1 if mode=="lag" else j
        x=px[:,j];y=vy[:,k]
        hit=valid&active[:,j]&active[:,k]&(out[:,0]==0)
        if mode=="box":
            hit&=(x>1e-9)&(x<1-1e-9)&(y>1e-9)&(y<1-1e-9)
        else:
            u=((x-a)*(h-f)-(y-f)*(c-a))/norm
            v0=((b-a)*(y-f)-(g-f)*(x-a))/norm
            hit&=(u>1e-9)&(v0>1e-9)&(1-u-v0>1e-9)
        out[hit]=np.c_[np.ones(n),np.full(n,(j+1)*step/30),x,y,np.sign(det)][hit]
    return out


def check():
    p=np.array([[0,2,0,1,1.5,.25,1.8]])
    v=np.exp(np.array([[0,0,2,1,1.5,.25,1.8]]))
    z=glyph(p,v,1)
    assert z[0,1]==6/30 and np.isclose(z[0,2],.125)
    assert glyph(p,v,1,"box")[0,1]==4/30
    np.testing.assert_array_equal(z,glyph(p[:,:6],v[:,:6],1))
    np.testing.assert_allclose(z,glyph(p*7,v*29,1),rtol=0,atol=1e-15)
    assert not glyph(p[:,:5],v[:,:5],1).any()


def fields(x,step):
    x=x.reshape(-1,30//step,step,5)
    o=np.log(x[:,:,0,0]);c=np.log(x[:,:,-1,3])
    return c-o,x[:,:,:,4].sum(2)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","box","lag")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,v=fields(z,1)
        for key in ("full","box","lag"):
            mat[key][s]=glyph(p,v,1,key)
        p,v=fields(z,5)
        mat["coarse"][s]=glyph(p,v,5)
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
    adj=ok[ii];pp={"base":q.copy()};counts={}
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
                        median_volume_coordinate=float(np.median(v[hit,3])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
