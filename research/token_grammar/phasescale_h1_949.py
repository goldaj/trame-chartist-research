"""H1-949: PHASECANCEL across three clocks."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.phasecancel_d1_863 import fields

PROTOCOL="9b51efb61ac74e43e6a7c7942e10ea57c3ca3b58828237293755c82ec9a97310"

def encode(ts,x,end,step,scale):
    result=[];ok=[]
    for i in range(0,len(end),1024):
        t=end[i:i+1024]
        grid=t[:,None]-step*np.arange(12*scale-1,-1,-1)
        ix=np.minimum(np.searchsorted(ts,grid),len(ts)-1)
        p=x[ix].reshape(len(t),12,scale,5)
        v=p[:,:,:,4].sum(2)
        good=(ts[ix]==grid).all(1)&np.isfinite(p).all((1,2,3))&(p[:,:,0,0]>0).all(1)&(p[:,:,-1,3]>0).all(1)&(v.sum(1)>0)
        op=p[:,:,0,0];ratio=np.divide(p[:,:,-1,3],op,out=np.ones(op.shape),where=op>0)
        tol=.0012*np.sqrt(step*scale/3600)
        a=np.where(ratio<np.exp(-tol),-1,np.where(ratio>np.exp(tol),1,0))
        a=np.where(v>0,a,0)
        f=fields(a);result.append(np.stack([f["full"],f["fixed"]],1));ok.append(good)
    return np.concatenate(result),np.concatenate(ok)

def check():
    t=np.arange(60)*60;e=np.array([t[-1]])
    x=np.ones((60,5));x[:,4]=1
    a,b=encode(t,x,e,60,5)
    assert b[0] and a[0,1,3]==1
    _,b=encode(t[1:],x[1:],e,60,5)
    assert not b[0]

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat={};g=oo.copy()
    for name,u,v,step,scale in (("hour",ht,hx,3600,1),("m5",mt,mx,60,5),("m1",mt,mx,60,1)):
        z,ok=encode(u,v,end,step,scale); g&=ok
        mat[name]=z
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&g
    rich=(ts<embargo)&g
    adj=g[ii];pp={"base":q.copy()};counts={};train_count={}
    assert rich.sum()>short.sum()>1000 and adj.any()
    for label,train in (("short",short),("long",rich)):
        for mode,j in (("event",0),("fixed",1)):
            add=np.zeros(len(t));n=np.zeros(len(t),int)
            for name,a in mat.items():
                z=a[:,j];has=z[:,0]>0;valid=adj&has[ii]
                key=f"{name}_{mode}_{label}"
                pp[key]=q.copy();counts[key]=int(valid.sum());train_count[key]=int((train&has).sum())
                if (train&has).sum()>=40 and valid.any():
                    pp[key][valid]=np.clip(q[valid]+.5*fit(z,yy,train&has,ii[valid]),0,1)
                    add[valid]+=pp[key][valid];n[valid]+=1
            mixed=np.divide(add,n,out=q.copy(),where=n>0)
            pp[f"mix_{mode}_{label}"]=mixed
            counts[f"mix_{mode}_{label}"]=int((n>0).sum())
    pp["cross"]=pp.pop("mix_event_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_counts=train_count,pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+chr(10))
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
