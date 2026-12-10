"""D1-856: restored phase remembered across erased small bodies."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="a5d61ed249c85c31d524d656e7664c0ef3a2eba4"

MOTIF=np.array([1,1,-1,-1])
def step(a,x):
    x=x[:,None]
    return np.where(x==0,a+1,np.minimum(a+1,np.roll(a+(x!=MOTIF),1,axis=1)))

def many(a):
    return (a==a.min(1,keepdims=True)).sum(1)

def scan(q,mode):
    n,L=q.shape
    out=np.zeros((n,8))
    a=np.zeros((n,4),int)
    for k in range(L):
        prev=many(a);a=step(a,q[:,k])
        if k<6:continue
        hi=q[:,k-4:k+1]
        hit=(prev>1)&(many(a)==1)&(hi==0).any(1)&(out[:,0]==0)
        if mode!="plain":
            s=np.zeros((n,4),int)
            for x in hi.T[:-1]:s=step(s,x)
            shadow=(many(s)>1)&(many(step(s,hi[:,-1]))==1)
            hit&=~shadow
        v=np.flatnonzero(hit);u=a[v].argmin(1);m=np.sort(a[v],axis=1)
        out[v]=np.c_[np.ones(len(v)),np.full(len(v),(k+1)/12),np.sin(.5*np.pi*u),np.cos(.5*np.pi*u),
                     (m[:,1]-m[:,0])/(k+1),(hi[v]==0).mean(1),prev[v]/4,m[:,0]/(k+1)]
        if mode=="ablated":out[v,2:]=0
    return out

def check():
    q=np.array([[1,-1,-1,-1,-1,0,-1],[0,0,0,0,0,0,-1]])
    x=scan(q,"full")
    assert x[0,1]==7/12 and x[1,0]==0
    np.testing.assert_array_equal(x[0],scan(np.c_[q,[1,1],[1,-1]],"full")[0])
    np.testing.assert_array_equal(x[:,:2],scan(q,"ablated")[:,:2])

def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","exact","ablated","plain")}
    good=np.zeros(len(end),bool)
    expect=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    z=x[ix].reshape(len(end),12,2,5)
    good=(ts[ix]==expect).all(1)&np.isfinite(z).all((1,2,3))
    body=z[:,:,1,3]-z[:,:,0,0]
    width=z[:,:,:,1].max(2)-z[:,:,:,2].min(2)
    for name in hits:
        q=np.where(abs(body)<= (0. if name=="exact" else .1)*width,0,np.sign(body))
        hits[name]=scan(q,name)
    for val in hits.values():val[~good]=0.
    return hits,good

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
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["exact"][ii,0]>0)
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
