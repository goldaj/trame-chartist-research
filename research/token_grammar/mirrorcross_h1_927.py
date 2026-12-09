"""H1-927: first opposing certification of forward or reverse alignment."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="763f3a1f236508dadb3a07da85c4ec887e3f0bca"

def glyph(b,w,step,mode):
    n,m=b.shape
    last=np.zeros(n,int);known=np.zeros(n,int)
    out=np.zeros((n,9))
    forward=(b==w).cumsum(1)
    for j in range(4,m+1):
        a,c=b[:,:j],w[:,:j]
        align=np.roll(c,1,axis=1) if mode=="rotated" else c[:,::-1]
        f=forward[:,j-1];g=(a==align).sum(1)
        lead=(f-g>=2).astype(int)-(g-f>=2).astype(int)
        accept=(lead!=0) if mode=="first" else (last!=0)&(lead==-last)
        take=accept&(out[:,0]==0)
        if take.any():
            z=np.c_[np.ones(n),np.full(n,j*step/30),known*step/30,last,lead,f/j,g/j,a.mean(1),c.mean(1)]
            out[take]=z[take]
        known=np.where((lead!=0)&(lead!=last),j,known)
        last=np.where(lead!=0,lead,last)
    return out

def check():
    rng=np.random.default_rng(20261209)
    b=rng.integers(-1,2,(1000,18));w=rng.integers(-1,2,(1000,18))
    r=glyph(b,w,1,"full");k=r[:,0]>0
    assert k.any() and (r[k,3]==-r[k,4]).all()
    np.testing.assert_array_equal(r,glyph(w,b,1,"full")[:,[0,1,2,3,4,5,6,8,7]])
    for i in np.flatnonzero(k)[:40]:
        n=int(round(r[i,1]*30))
        np.testing.assert_array_equal(r[i],glyph(b[i:i+1,:n],w[i:i+1,:n],1,"full")[0])
        assert not glyph(b[i:i+1,:n-1],w[i:i+1,:n-1],1,"full").any()
    assert not glyph(np.ones((1,10)),np.ones((1,10)),1,"full").any()

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,9)) for k in ("full","coarse","first","rotated")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u,v=np.sign(np.round(fields(z,1),12)).transpose(2,0,1)
        for k in ("full","first","rotated"):mat[k][s]=glyph(u,v,1,k)
        u,v=np.sign(np.round(fields(z,5),12)).transpose(2,0,1)
        mat["coarse"][s]=glyph(u,v,5,"full")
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
                        median_previous_certificate_fraction=float(np.median(v[hit,2])) if hit.any() else None,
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
