"""D1-805: resolving which barrier was reached most recently."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="545e65441aa212fd2f2a0b8c431e012145beb358"
def punctuation(h,l,c,active,low,high,step,mode):
    n,w=h.shape
    last=np.full(n,-1)
    out=np.zeros((n,7))
    span=high-low
    for j in range(w):
        a=h[:,j]>=high;b=l[:,j]<=low
        inside=(c[:,j]>low)&(c[:,j]<high)
        ambiguous=active[:,j]&a&b&inside
        upper=(a&(~b))|(a&b&(c[:,j]>=high))
        lower=(b&(~a))|(a&b&(c[:,j]<=low))
        known=active[:,j]&(upper|lower)&(span>0)
        hit=(out[:,0]==0)&known
        if mode=="full":hit&=(last>=0)&inside
        elif mode=="outside":hit&=last>=0
        elif mode=="free":hit&=inside
        den=np.where(span>0,span,1.)
        age=(30+(j+1)*step)/360
        diff=np.where(last>=0,(j-last)*step/330,0.)
        q=np.c_[np.ones(n),np.full(n,age),np.where(upper,1,-1),diff,
               np.minimum((h[:,j]-l[:,j])/den,8.)/8,
               np.clip(2*(c[:,j]-low)/den-1,-4,4)/4,
               (last>=0).astype(float)]
        out[hit]=q[hit]
        last[known]=-1
        last[ambiguous]=j
    return out


def check():
    h=np.array([[13.,12.5]]);l=np.array([[9.,10.5]]);c=np.array([[11.,11.]])
    on=np.ones_like(h,bool);lo=np.array([10.]);hi=np.array([12.])
    z=punctuation(h,l,c,on,lo,hi,1,"full")
    assert z.tolist()==[[1.,32/360,1.,1/330,1/8,0.,1.]]
    c[0,1]=12.5
    assert not punctuation(h,l,c,on,lo,hi,1,"full").any()
    assert punctuation(h,l,c,on,lo,hi,1,"outside")[0,0]==1
    assert not punctuation(h[:,1:],l[:,1:],c[:,1:],on[:,1:],lo,hi,1,"outside").any()
    c[0,1]=11.
    np.testing.assert_array_equal(z,punctuation(np.c_[h,[18.]],np.c_[l,[1.]],np.c_[c,[12.]],np.c_[on,[True]],lo,hi,1,"full"))


def fields(x,step):
    q=x.reshape(len(x),330//step,step,5)
    active=q[:,:,:,4]>0
    hi=np.where(active,q[:,:,:,1],-np.inf).max(2)
    lo=np.where(active,q[:,:,:,2],np.inf).min(2)
    ix=step-1-active[:,:,::-1].argmax(2)
    close=np.take_along_axis(q[:,:,:,3],ix[:,:,None],axis=2)[:,:,0]
    any_=active.any(2)
    return np.where(any_,hi,close),np.where(any_,lo,close),close,any_


def forms(ts,x,end):
    hits={k:np.zeros((len(end),7)) for k in ("full","coarse","outside","free")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        opening=x0[:,:30]; act=opening[:,:,4]>0
        high=np.where(act,opening[:,:,1],-np.inf).max(1)
        low=np.where(act,opening[:,:,2],np.inf).min(1)
        ok=act.any(1)&(high>low)
        valid[s]=(ts[ix]==expected).all(1)&ok&np.isfinite(x0).all((1,2))
        high=np.where(ok,high,0.);low=np.where(ok,low,0.)
        mid=(high+low)*.5;gap=(high-low)/8.
        u=fields(x0[:,30:],1)
        for k in ("full","outside","free"):hits[k][s]=punctuation(*u,mid-gap,mid+gap,1,k)
        u=fields(x0[:,30:],5);hits["coarse"][s]=punctuation(*u,mid-gap,mid+gap,5,"full")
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
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_minutes=age,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
