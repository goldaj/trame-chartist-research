"""D1-799: an order-dependent seam at a histogram return."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="cead3d89fd2b9d718f3f29de311980b46bcb8354"
def punctuation(a,b,mode):
    n,w=a.shape
    ca=np.zeros((n,3),int); cb=ca.copy()
    ia=np.zeros(n,int); ib=ia.copy()
    levels=np.arange(-1,2)[None,:]
    worst=np.zeros(n,int)
    out=np.zeros((n,6))
    for j in range(w):
        p,q=a[:,j],b[:,j]
        ia+=(ca*np.sign(p[:,None]-levels)).sum(1)
        ib+=(cb*np.sign(q[:,None]-levels)).sum(1)
        ca+=p[:,None]==levels
        cb+=q[:,None]==levels
        d=np.abs(ca-cb).sum(1)
        hit=(out[:,0]==0)&(j>=2)&(d==0)&(worst>0)
        if mode=="full":hit&=ia!=ib
        if mode=="fixed":hit=np.full(n,j==w-1)
        worst=np.maximum(worst,d)
        v=np.c_[np.ones(n),np.full(n,(j+1)/24),p,q,worst/(2*(j+1)),(ia-ib)/max(1,j*(j+1)/2)]
        out[hit]=v[hit]
    return out


def check():
    a=np.array([[1,-1,1,0]])
    b=np.array([[-1,1,1,-1]])
    x=punctuation(a,b,"full")
    assert x[0,1]==3/24 and x[0,-1]==-2/3
    assert not punctuation(a[:,:2],b[:,:2],"full").any()
    np.testing.assert_array_equal(x,punctuation(a[:,:3],b[:,:3],"full"))
    np.testing.assert_array_equal(x,punctuation(a,np.array([[-1,1,1,0]]),"full"))
    c=np.array([[0,1,-1,0]])
    d=np.array([[1,-1,0,0]])
    assert not punctuation(c,d,"full").any() and punctuation(c,d,"unordered")[0,0]==1


def votes(x,step):
    q=x.reshape(len(x),24,15//step,step,5)
    active=q[:,:,:,:,4].sum(3)>0
    votes=np.where(active,np.sign(q[:,:,:,-1,3]-q[:,:,:,0,0]),0.)
    native=np.where(active.any(2),np.sign(q[:,:,-1,-1,3]-q[:,:,0,0,0]),0.)
    return native.astype(np.int8),np.sign(votes.sum(2)).astype(np.int8)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),6)) for k in ("full","coarse","unordered","fixed")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u,v=votes(x0,1),votes(x0,5)
        for k,r,mode in (("full",u,"full"),("coarse",v,"full"),("unordered",u,"unordered"),("fixed",u,"fixed")):
            hits[k][s]=punctuation(*r,mode)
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
    overlap=adj.copy()
    for k in ("full","coarse","unordered","fixed"): overlap&=mat[k][ii,0]>0
    assert overlap.any()
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_minutes=age,
      shared_closed=summary(t[overlap],y[overlap],p[overlap],{k:v[overlap] for k,v in pp.items()}),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
