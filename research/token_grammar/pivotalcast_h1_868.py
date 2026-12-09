"""H1-868: only one candle can reverse the volume-weighted majority."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="5e3b625909cb1b5e5d51b2f38e28153582af283e"
def glyph(p,v,step,mode="full"):
    n,w=p.shape
    out=np.zeros((n,5))
    v=np.where(p!=0,v,0)
    p=np.where(v>0,p,0)
    pv=p*v
    cnt=p.cumsum(1);sig=pv.cumsum(1);tot=v.cumsum(1)
    enough=(p!=0).cumsum(1)>=5
    rows=np.arange(n)
    for j in range(4,w):
        majority=np.sign(cnt[:,j])
        tol=1e-12*np.maximum(1.,tot[:,j])
        piv=(sig[:,j,None]-pv[:,:j+1])*majority[:,None]>tol[:,None]
        k=piv.sum(1)
        hit=(sig[:,j]*majority<-tol)&enough[:,j]&(out[:,0]==0)
        if mode=="full":hit&=k==1
        if mode=="multi":hit&=k>=2
        where=v[:,:j+1].argmax(1) if mode=="any" else j-piv[:,::-1].argmax(1)
        weight=np.divide(v[rows,where],tot[:,j],out=np.zeros(n),where=tot[:,j]>0)
        z=np.c_[np.ones(n),np.full(n,(j+1)*step/30),majority,(j-where)*step/30,weight]
        out[hit]=z[hit]
    return out


def check():
    p=np.array([[1.,1.,1.,-1.,-1.,1.]])
    v=np.array([[1.,1.,1.,6.,2.,5.]])
    z=glyph(p,v,1)
    assert z[0,1]==5/30 and z[0,3]==1/30 and z[0,4]==6/11
    np.testing.assert_array_equal(z,glyph(p[:,:5],v[:,:5],1))
    w=np.array([[1.,1.,1.,2.,2.]])
    assert not glyph(p[:,:5],w,1).any()
    assert glyph(p[:,:5],w,1,"multi")[0,0]==1
    w[0,3]=1
    assert not glyph(p[:,:5],w,1,"any").any()


def fields(x,step):
    x=x.reshape(-1,30//step,step,5)
    o=np.log(x[:,:,0,0]);c=np.log(x[:,:,-1,3])
    return np.sign(np.round(c-o,12)),x[:,:,:,4].sum(2)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","any","multi")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,v=fields(z,1)
        for key in ("full","any","multi"):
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
            if c.any() and (train&closed).any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_pivot_age_norm=float(np.median(v[hit,3])) if hit.any() else None,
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
