"""H1-879: first robustness to omission of a contiguous pair."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="81298d8cca13e4f5759836187a26f71186936aff"
def glyph(r,active,step,mode):
    n,w=r.shape
    x=np.where(active,r,0.)
    su=x.cumsum(1);m=abs(x).cumsum(1)
    pairs=x if mode=="single" else np.c_[np.zeros(n),x[:,:-1]+x[:,1:]]
    if mode!="single":pairs[:,0]=pairs[:,1]
    lo=np.minimum.accumulate(pairs,axis=1)
    hi=np.maximum.accumulate(pairs,axis=1)
    s=np.sign(su)
    margin=np.where(s>0,su-hi,lo-su)
    rob=(abs(su)>1e-12)&(margin>1e-12)
    hit=rob&active
    if mode!="any":
        hit[:,1:]&=~rob[:,:-1]&(s[:,1:]==s[:,:-1])&(abs(su[:,:-1])>1e-12)
    hit[:,:4]=False
    j=hit.argmax(1);closed=hit.any(1);k=np.arange(n)
    den=np.maximum(m[k,j],1e-12)
    out=np.c_[closed,(j+1)*step/30,s[k,j],margin[k,j]/den,su[k,j]/den]
    out[~closed]=0
    return out


def check():
    x=np.array([[3.,3.,-1.,-1.,3.,-2.]])
    a=np.ones_like(x,bool)
    z=glyph(x,a,1,"full")
    assert z[0,1]==5/30 and np.isclose(z[0,3],1/11)
    assert not glyph(x,a,1,"single").any()
    np.testing.assert_array_equal(z,glyph(x[:,:5],a[:,:5],1,"full"))


def fields(x,step):
    x=x.reshape(-1,30//step,step,5)
    o=np.log(x[:,:,0,0]);c=np.log(x[:,:,-1,3])
    return c-o,x[:,:,:,4].sum(2)>0


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","single","any")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,v=fields(z,1)
        for key in ("full","single","any"):
            mat[key][s]=glyph(p,v,1,key)
        p,v=fields(z,5)
        mat["coarse"][s]=glyph(p,v,5,"full")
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
                        median_worst_margin=float(np.median(v[hit,3])) if hit.any() else None,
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
