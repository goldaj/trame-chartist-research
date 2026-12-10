"""D1-863: exact cancellation across two phase clocks."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="4e5008a7e67f7514aeafbb72be9e38a9bff9f75c"

def fields(r):
    n=len(r);mat={k:np.zeros((n,8)) for k in ("full","third","parity","fixed","ablated")}
    for k in (6,9,12):
        s=r[:,:k]
        l=s[:,::2].sum(1);m=s[:,1::2].sum(1)
        p=np.stack([s[:,j::3].sum(1) for j in range(3)],1)
        gap=np.ptp(p,axis=1);b=gap==0;c=l*m<0
        f=np.column_stack([np.ones(n),np.full(n,k/12),s.mean(1),(s==0).mean(1),
                      s[:,0],s[:,-1],(l-m)/k,gap/k])
        for name,hit in (("full",b&c),("third",b),("parity",c)):
            accept=hit&(mat[name][:,0]==0);mat[name][accept]=f[accept]
        if k==12:mat["fixed"][:]=f
    mat["ablated"][:,:2]=mat["full"][:,:2]
    return mat

def check():
    a=np.array([[1,1,1,-1,-1,-1],[1,1,-1,-1,1,-1]])
    x=np.c_[a,np.zeros((2,6),int)]
    v=fields(x)["full"]
    assert v[:,0].tolist()==[1,0] and v[0,1]==.5
    assert a.sum(1).tolist()==[0,0]
    np.testing.assert_array_equal(fields(-x)["full"][:,:2],v[:,:2])
    x[0,6:]=1
    np.testing.assert_array_equal(fields(x)["full"][0],v[0])

def forms(ts,x,end):
    expect=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    z=x[ix].reshape(len(end),12,2,5)
    op=z[:,:,0,0];ratio=np.divide(z[:,:,1,3],op,out=np.ones(op.shape),where=op>0)
    good=(ts[ix]==expect).all(1)&np.isfinite(z).all((1,2,3))&(op>0).all(1)
    r=np.where(ratio<.9988,-1,np.where(ratio>1.0012,1,0))
    h=fields(r)
    for v in h.values():v[~good]=0
    return h,good

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(ht,hx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    train_emissions={}
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["fixed"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_hours=age,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
