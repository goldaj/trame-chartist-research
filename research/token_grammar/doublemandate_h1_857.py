"""H1-857: price and participation majorities locked against every suffix."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="e0b9ad4533613f2d1b7a82d443a16fe6d1f82ccb"
def glyph(p,v,step,mode="full"):
    n,w=p.shape
    out=np.zeros((n,6))
    rem=np.arange(w-1,-1,-1)
    a=p.cumsum(1);b=v.cumsum(1)
    ma=abs(a)>rem;mb=abs(b)>rem
    age=(ma.argmax(1)-mb.argmax(1))*step/30
    fit=a*b<0
    if mode!="early":fit&=ma&mb
    if mode=="term":fit[:,:-1]=False
    j=fit.argmax(1);hit=fit.any(1);rows=np.arange(n)
    if mode=="early":age=np.zeros(n)
    x=np.c_[hit,(j+1)*step/30,np.sign(a[rows,j]),abs(a[rows,j])/w,abs(b[rows,j])/w,age]
    out[hit]=x[hit]
    return out


def check():
    from itertools import product
    votes=np.array(list(product([-1,0,1],repeat=4)),dtype=int)
    ap=np.repeat(votes,len(votes),axis=0);bv=np.tile(votes,(len(votes),1))
    a=glyph(ap,bv,1);z=glyph(ap,bv,1,"term")
    np.testing.assert_array_equal(a[:,0],z[:,0])
    for p,v,x in zip(ap[a[:,0]>0],bv[a[:,0]>0],a[a[:,0]>0]):
        j=round(x[1]*30);r=len(p)-j
        assert abs(sum(p[:j]))>r and abs(sum(v[:j]))>r
        for suff in product([-1,0,1],repeat=r):
            follow=np.array(suff)
            np.testing.assert_array_equal(x,glyph(np.r_[p[:j],follow][None],
                                               np.r_[v[:j],-follow][None],1)[0])
    p=np.array([[1,1,1,-1]]);v=-p
    assert glyph(p,v,1)[0,1]==3/30


def fields(x,step):
    x=x.reshape(-1,60//step,step,5);w=30//step
    p=np.sign(np.round(np.log(x[:,w:,-1,3]/x[:,w:,0,0]),12))
    v=x[:,:,:,4].sum(2)
    d=np.sign(v[:,w:]-np.median(v[:,:w],axis=1,keepdims=True))
    return p,d


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","early","term")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,v=fields(z,1)
        for key in ("full","early","term"):
            mat[key][s]=glyph(p,v,1,key)
        p,v=fields(z,5)
        mat["coarse"][s]=glyph(p,v,5)
    np.testing.assert_array_equal(mat["full"][:,0],mat["term"][:,0])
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
                        median_price_lead=float(np.median(v[hit,3])) if hit.any() else None,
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
