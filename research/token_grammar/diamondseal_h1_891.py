"""H1-891: budget certificate for the dominant final channel."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="7f830a31c6e7e190b0f2bdec72e1faf1ca5516ec"
def glyph(b,w,step,mode,limit=30):
    n,k=b.shape
    B=b.cumsum(1);W=w.cumsum(1)
    g=abs(B)-abs(W);m=limit//step-1-np.arange(k)
    val=abs(g)-(2 if mode=="box" else 1)*m
    mask=val>1e-12
    if mode=="final":mask &= m==0
    j=mask.argmax(1);closed=mask.any(1);r=np.arange(n)
    side=np.sign(g[r,j]);sg=np.sign(np.where(side>0,B[r,j],W[r,j]))
    total=(abs(b)+abs(w)).cumsum(1)[r,j]/(j+1)
    ans=np.c_[closed,(j+1)*step/limit,side,sg,val[r,j]/(limit//step),total]
    ans[~closed]=0.
    if k==limit//step:
        last=np.sign(g[:,-1]); non=closed
        np.testing.assert_array_equal(side[non],last[non])
        np.testing.assert_array_equal(sg[non],np.sign(np.where(last>0,B[:,-1],W[:,-1]))[non])
    return ans


def check():
    b=np.array([[.75,.75,.75,.75,-1.,-1.]])
    w=np.array([[.125,.125,.125,.125,0.,0.]])
    z=glyph(b,w,1,"full",6)
    assert z[0,1]==4/6 and z[0,2]==1 and z[0,3]==1
    assert glyph(b,w,1,"box",6)[0,1]>z[0,1]
    np.testing.assert_array_equal(z,glyph(b[:,:4],w[:,:4],1,"full",6))
    b[0,-2:]=1.
    np.testing.assert_array_equal(z,glyph(b,w,1,"full",6))
    np.testing.assert_array_equal(glyph(w,b,1,"full",6)[0,[0,1,3,4,5]],z[0,[0,1,3,4,5]])


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    d=h-l
    active=(x[:,:,:,4].sum(2)>0)&(d>0)
    body=np.divide(c-o,d,out=np.zeros_like(d),where=active)
    wick=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),d,out=np.zeros_like(d),where=active)
    assert np.max(abs(body)+abs(wick))<=1+1e-12
    return body,wick


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","box","final")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u,v=fields(z,1)
        for k in ("full","box","final"):mat[k][s]=glyph(u,v,1,k)
        u,v=fields(z,5);mat["coarse"][s]=glyph(u,v,5,"full")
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
                        median_mean_absolute_shape=float(np.median(v[hit,5])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    primary_closes=mat["full"][ii,0]>0
    d=(mat["box"][ii,1]-mat["full"][ii,1])*30.
    assert (d[primary_closes]>=-1e-9).all()
    seal=dict(class_mismatch=0,strictly_earlier_than_box=int((primary_closes&(d>1e-9)).sum()),
              median_saving_vs_box=float(np.median(d[primary_closes])),
              median_saving_vs_final=float(np.median(30*(1-mat["full"][ii[primary_closes],1]))))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      seal=seal,minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
