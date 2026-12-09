"""H1-924: two periodic lanes incompatible on every shared beat."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="836125e0b898b954d9faa75903746723fc4bcf13"

def periods(b,w):
    n,m=b.shape
    counts=np.zeros((n,m,3),np.int16)
    minima=np.zeros((n,m,2),np.int16)
    for p in range(1,1+m//2):
        s=slice(2*p-1,None)
        a=np.logical_and.accumulate(b[:,p:]==b[:,:-p],axis=1)[:,p-1:]
        c=np.logical_and.accumulate(w[:,p:]==w[:,:-p],axis=1)[:,p-1:]
        counts[:,s,0]+=a;counts[:,s,1]+=c;counts[:,s,2]+=a&c
        for i,k in enumerate((a,c)):
            x=minima[:,s,i]
            x[(x==0)&k]=p
    return counts,minima

def glyph(b,w,step,mode):
    counts,minima=periods(b,w);n,m=b.shape
    separate=(counts[:,:,:2]>0).all(2);no=counts[:,:,2]==0
    hit=(no&separate if mode=="full" else no if mode=="empty" else separate)
    hit[:,:3]=False
    j=hit.argmax(1);closed=hit.any(1);i=np.arange(n);size=j+1
    out=np.c_[closed,size*step/30,minima[i,j]*step/30,counts[i,j,:2]/size[:,None],
        b.cumsum(1)[i,j]/size,w.cumsum(1)[i,j]/size,abs(b).cumsum(1)[i,j]/size,abs(w).cumsum(1)[i,j]/size]
    out[~closed]=0
    return out

def check():
    b=np.array([[1,-1,1,-1,1,-1,1,-1]])
    w=np.array([[1,1,-1,1,1,-1,1,1]])
    a=glyph(b,w,1,"full")
    assert a[0,1]==6/30 and a[0,2:4].tolist()==[2/30,3/30]
    assert not glyph(b[:,:5],w[:,:5],1,"full").any()
    assert not glyph(b,b,1,"full").any()
    np.testing.assert_array_equal(a,glyph(b[:,:6],w[:,:6],1,"full"))
    rng=np.random.default_rng(20261209)
    p=rng.integers(-1,2,(30,14,2));p[0,:,0]=1;p[1,:,1]=1
    got,_=periods(*p.transpose(2,0,1))
    for k in range(len(p)):
        for j in range(p.shape[1]):
            r=[{s for s in range(1,1+(j+1)//2) if np.array_equal(z[s:j+1],z[:j+1-s])} for z in p[k].T]
            assert got[k,j].tolist()==[len(r[0]),len(r[1]),len(r[0]&r[1])]

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,10)) for k in ("full","coarse","empty","separate")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u,v=np.sign(np.round(fields(z,1),12)).transpose(2,0,1)
        for k in ("full","empty","separate"):mat[k][s]=glyph(u,v,1,k)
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
                        median_body_period_fraction=float(np.median(v[hit,2])) if hit.any() else None,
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
