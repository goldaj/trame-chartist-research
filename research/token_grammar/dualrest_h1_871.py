"""H1-871: first shared rest after established independent accents."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="d1ab9ab1c99a8d4a7b7317d428311f012fdb5d7b"
def glyph(body,vol,active,side,step,mode="full"):
    n,w2=body.shape;w=w2//2
    ix=np.arange(w)
    b=np.sort(np.where(body[:,:w],ix,-1),axis=1)[:,-2:]
    v=np.sort(np.where(vol[:,:w],ix,-1),axis=1)[:,-2:]
    p=b[:,1]-b[:,0];q=v[:,1]-v[:,0]
    good=(b[:,0]>=0)&(v[:,0]>=0)&(p>=2)&(q>=2)&(p!=q)
    heard1=np.zeros(n,bool);heard2=np.zeros(n,bool)
    result=np.zeros((n,5))
    for j in range(w,w2):
        a=(j-b[:,1])%np.maximum(1,p)==0
        c=(j-v[:,1]-(mode=="lag"))%np.maximum(1,q)==0
        hit=good&a&c&heard1&heard2&active[:,j]&(result[:,0]==0)
        if mode=="play":hit&=body[:,j]&vol[:,j]
        else:hit&=~body[:,j]&~vol[:,j]
        result[hit]=np.c_[np.ones(n),np.full(n,(j-w+1)*step/30),
                           p*step/30,q*step/30,side[:,j]][hit]
        heard1|=a&~c&body[:,j];heard2|=c&~a&vol[:,j]
    return result


def check():
    b=np.zeros((1,16),bool);v=b.copy()
    b[:,[2,4,6,8]]=1;v[:,[0,3,6,9]]=1
    g=np.ones_like(b);d=np.ones_like(b).astype(float)
    z=glyph(b,v,g,d,1)
    assert z[0,1]==5/30 and z[0,2]==2/30 and z[0,3]==3/30
    b[0,13:]=True;v[0,13:]=True
    np.testing.assert_equal(glyph(b,v,g,d,1),z)
    g[0,12]=False;assert not glyph(b,v,g,d,1).any()


def fields(x,step):
    x=x.reshape(-1,60//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    span=x[...,1].max(2)-x[...,2].min(2)
    vol=x[:,:,:,4].sum(2);act=vol>0
    z=vol[:,:30//step];n=(z>0).sum(1)
    s=np.sort(np.where(z>0,z,np.inf),axis=1)
    r=np.arange(len(s))
    med=(s[r,np.maximum(0,(n-1)//2)]+s[r,n//2])/2
    return (abs(c-o)>=.60*span)&(span>0)&act,(vol>med[:,None])&(n[:,None]>=3),act,np.sign(c-o)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","lag","play")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        one=fields(z,1)
        for key in ("full","lag","play"):
            mat[key][s]=glyph(*one,1,key)
        mat["coarse"][s]=glyph(*fields(z,5),5)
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
                        median_volume_period_norm=float(np.median(v[hit,3])) if hit.any() else None,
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
