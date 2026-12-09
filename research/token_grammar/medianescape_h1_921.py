"""H1-921: a paired price-ratio median escapes the two marginal medians."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="5024fe6ddc6ed675ff3ad3e9b9b98accbbb513b5"

def glyph(b,w,step,mode):
    out=np.zeros((len(b),8))
    for j in range(5,b.shape[1]+1):
        a,c=b[:,:j],w[:,:j]
        op=np.mean if mode=="linear" else np.median
        f,g,h=[op(x,axis=1) for x in (a,c,(a+c)/2)]
        side=(h>np.maximum(f,g)).astype(int)-(h<np.minimum(f,g)).astype(int)
        gap=np.maximum(0,np.maximum(h-np.maximum(f,g),np.minimum(f,g)-h))
        mask=(out[:,0]==0)&(gap>=.1-1e-12)
        if mode=="fixed":
            mask[:]=(j==5)
        vv=np.c_[np.ones(len(b)),np.full(len(b),(j+1)*step/30),gap,side,f,g,h,
                 (np.sign(a)*np.sign(c)).mean(1)]
        out[mask]=vv[mask]
        if mode=="fixed":break
    return out

def check():
    b=np.array([[1.,-.6,0.,1.,-.6,0.]])
    a=np.array([[-.6,1.,0.,-.6,1.,0.]])
    r=glyph(b,a,1,"full")
    assert r[0,1]==6/30 and abs(r[0,2]-.2)<1e-12
    np.testing.assert_array_equal(r,glyph(b[:,:5],a[:,:5],1,"full"))
    np.testing.assert_array_equal(r,glyph(a,b,1,"full"))
    assert not glyph(b,a,1,"linear").any()
    assert not glyph(a,a,1,"full").any()
    rng=np.random.default_rng(20261209)
    v=rng.uniform(-1,1,(20,12,2))
    assert not glyph(v[:,:,0],v[:,:,1],1,"linear").any()

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("full","coarse","lag","fixed","linear")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u,v=fields(z,1).transpose(2,0,1)
        for k in ("full","fixed","linear"):mat[k][s]=glyph(u[:,1:],v[:,1:],1,k)
        mat["lag"][s]=glyph(u[:,1:],v[:,:-1],1,"full")
        u,v=fields(z,5).transpose(2,0,1)
        mat["coarse"][s]=glyph(u[:,1:],v[:,1:],5,"full")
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
                        median_escape_gap=float(np.median(v[hit,2])) if hit.any() else None,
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
