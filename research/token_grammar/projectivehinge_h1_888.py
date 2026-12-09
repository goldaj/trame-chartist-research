"""H1-888: causal log cross-ratio crossings between price and time."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="fff9590e4d38eec68a70e6457abf2e411245ff9c"
def log_ratio(x):
    a,b,c=np.diff(x,axis=1).T
    return np.log1p(np.divide(a*c,(a+b+c)*b,out=np.zeros_like(a),where=(a>0)&(b>0)&(c>0)))


def glyph(close,ok,step,mode):
    n,w=close.shape
    out=np.zeros((n,6))
    for direction in (1,-1):
        p=close*direction
        points=np.zeros((n,4));times=np.zeros((n,4))
        top=np.full(n,-np.inf);ct=np.zeros(n,int)
        prev=np.zeros(n)
        found=np.zeros((n,6))
        for j in range(w):
            new=ok[:,j]&(p[:,j]>top+1e-12)
            if not new.any():continue
            k=np.flatnonzero(new)
            points[k,:-1]=points[k,1:];points[k,-1]=p[k,j]
            times[k,:-1]=times[k,1:];times[k,-1]=(j+1)*step
            top[k]=p[k,j];ct[k]+=1
            q=k[ct[k]>=4]
            if not len(q):continue
            signal=log_ratio(points[q])-(np.log(4/3) if mode=="rank" else log_ratio(times[q]))
            st=np.where(abs(signal)>1e-12,np.sign(signal),0.)
            cond=st!=0 if mode=="first" else st*prev[q]<0
            hit=(found[q,0]==0)&cond
            found[q[hit]]=np.c_[np.ones(len(q)),np.full(len(q),(j+1)*step/30),
                           np.full(len(q),direction),st,np.clip(signal,-2,2)/2,
                           (times[q,-1]-times[q,0])/30][hit]
            prev[q]=np.where(st!=0,st,prev[q])
        take=(found[:,0]>0)&((out[:,0]==0)|(found[:,1]<out[:,1]))
        out[take]=found[take]
    return out


def check():
    x=np.array([[0.,1.,2.,4.,5.]])
    z=glyph(x,np.ones_like(x,bool),1,"full")
    assert z[0,1]==5/30 and z[0,2]==1 and z[0,3]==-1
    assert not glyph(x[:,:4],np.ones_like(x[:,:4],bool),1,"full").any()
    x=np.c_[x,[-5.],[7.]]
    np.testing.assert_array_equal(z,glyph(x,np.ones_like(x,bool),1,"full"))
    np.testing.assert_allclose(z,glyph(3*x+12,np.ones_like(x,bool),1,"full"))
    a=np.array([[0.,1.,2.,4.]])
    assert np.isclose(log_ratio(a)[0],np.log(1.5))


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    return np.log(x[:,:,-1,3]),x[:,:,:,4].sum(2)>0


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","rank","first")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,w=fields(z,1)
        for k in ("full","rank","first"):mat[k][s]=glyph(p,w,1,k)
        p,w=fields(z,5)
        mat["coarse"][s]=glyph(p,w,5,"full")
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
                        median_quartet_span_min=float(np.median(v[hit,5])*30) if hit.any() else None,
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
