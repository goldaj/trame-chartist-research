"""D1-797: a forbidden prefix whose maximal proper factors are present."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="6b57579e7320199949dee2c1b40191c2037340cd"
from research.token_grammar.prefixwitness_d1_784 import symbols


def read_word(prior,new,step,mode):
    n,w=prior.shape
    out=np.zeros((n,6))
    if mode=="reverse":prior=prior[:,::-1]
    for k in range(3,min(6,new.shape[1])+1):
        lead=np.lib.stride_tricks.sliding_window_view(prior,k-1,axis=-1)
        whole=np.lib.stride_tricks.sliding_window_view(prior,k,axis=-1)
        found=(whole==new[:,None,:k]).all(2).any(1)
        p0=(lead==new[:,None,:k-1]).all(2).sum(1)
        p1=(lead==new[:,None,1:k]).all(2).sum(1)
        hit=(out[:,0]==0)&~found&(new[:,k-1]<6)
        if mode!="loose":hit&=(p0>0)&(p1>0)
        out[hit]=np.c_[np.ones(n),np.full(n,k*step/60),np.full(n,k/6),
                      new[:,k-1]//2-1,p0/lead.shape[1],p1/lead.shape[1]][hit]
    return out


def check():
    prev=np.array([[0,2,3,2,4,1]])
    x=np.array([[0,2,4,1,1,1]])
    z=read_word(prev,x,1,"full")
    assert z[0,1]==3/60 and z[0,4]>0 and z[0,5]>0
    np.testing.assert_array_equal(z,read_word(prev,x[:,:3],1,"full"))
    y=np.array([[0,2,5,1,1,1]])
    assert not read_word(prev,y,1,"full").any()
    assert read_word(prev,y,1,"loose")[0,0]==1
    assert not read_word(prev,np.array([[0,5,4,1,1,1]]),1,"full").any()


def forms(ts,x,end):
    hits={k:np.zeros((len(end),6)) for k in ("full","coarse","reverse","loose")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(419,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=symbols(x0,1);v=symbols(x0,5)
        for k,r,st,mode in (("full",u,1,"full"),("reverse",u,1,"reverse"),("loose",u,1,"loose"),("coarse",v,5,"full")):
            before=r[:,:-1].reshape(-1,r.shape[-1]);after=r[:,1:,:6].reshape(-1,6)
            f=read_word(before,after,st,mode).reshape(len(r),6,6)
            good=f[:,:,0]>0
            j=good.argmax(1);z=f[np.arange(len(r)),j]
            z[:,1]=(z[:,1]+j)/6
            z[~good.any(1)]=0
            hits[k][s]=z
    return hits,valid


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(mt,mx,end)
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
        counts[name]=int(closed.sum());age[name]=float(360*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_minutes=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
