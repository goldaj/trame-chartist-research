"""D1-774: nested compensating price and participation vote episodes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="dbdfb6fea377c7917d5c2c155062964f30444f1f"
def brackets(x):
    w=x.shape[-1]
    k=np.arange(w)
    mask=x!=0
    opened=np.where(mask.any(-1),mask.argmax(-1),w)
    sg=np.take_along_axis(x,np.minimum(opened,w-1)[...,None],axis=-1)[...,0]
    back=(x.cumsum(-1)==0)&(k>opened[...,None])
    close=np.where(back.any(-1),back.argmax(-1),w)
    return opened,close,sg


def token(p,v,step,mode):
    n,w,k=p.shape
    a,b,pa=brackets(p);c,d,pv=brackets(v)
    closed=(b<k)&(d<k)
    if mode=="inverse":hit=(c<a)&(a<b)&(b<d)
    elif mode=="crossed":hit=(a<c)&(c<b)&(b<d)
    else:hit=(a<c)&(c<d)&(d<b)
    hit&=closed
    j=hit.argmax(1);use=hit.any(1);r=np.arange(n)
    out=np.c_[use,(j*30+(np.maximum(b[r,j],d[r,j])+1)*step)/1440,
             pa[r,j],pv[r,j],(d[r,j]-c[r,j])/np.maximum(b[r,j]-a[r,j],1)]
    out[~use]=0
    return out


def check():
    p=np.array([[[1,1,0,-1,-1,0]]])
    v=np.array([[[0,1,-1,0,0,0]]])
    z=token(p,v,1,"full")
    assert z[0,1]==5/1440 and z[0,4]==.25
    assert not token(p,v,1,"crossed").any()
    assert token(v,p,1,"inverse").any()
    assert not token(p[:,:,:4],v[:,:,:4],1,"full").any()
    v[0,0,2]=0;v[0,0,4]=-1
    assert not token(p,v,1,"full").any()


def votes(raw,step):
    z=raw.reshape(-1,49,30//step,step,5)
    close=z[:,:,:,-1,3];op=z[:,:,:,0,0]
    volume=z[:,:,:,:,4].sum(3)
    p=np.sign(np.round(np.log(close[:,1:]/op[:,1:]),12))
    m=np.median(volume[:,:-1],axis=2,keepdims=True)
    return p,np.sign(volume[:,1:]-m)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","crossed","inverse")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(1469,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u,v=votes(x0,1)
        for k in ("full","crossed","inverse"):hits[k][s]=token(u,v,1,k)
        u,v=votes(x0,5)
        hits["coarse"][s]=token(u,v,5,"full")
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
        counts[name]=int(closed.sum());age[name]=float(1440*np.mean(qx[sel,1][closed])) if closed.any() else None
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
