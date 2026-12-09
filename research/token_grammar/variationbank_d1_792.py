"""D1-792: reversal across four quarters of previously known energy."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="2a053c6337f7118afbd6491b2ce733fcd61f4ff8"
def scan(r,budget,step,mode):
    n,w,k=r.shape
    c=np.cumsum(r**2,axis=2)
    rs=np.sign(r)
    is_cross=c[...,None]>=budget[:,:,None,None]*np.array([.25,.5,.75,1.])-1e-22
    j=is_cross.argmax(2)
    valid=(budget>1e-20)&is_cross[:,:,:,3].any(2)
    flips=np.take_along_axis(rs,j,axis=2)
    hit=valid
    if mode!="all":
        hit=hit&(flips[:,:,0]==flips[:,:,1])&(flips[:,:,2]==flips[:,:,3])&(flips[:,:,0]*flips[:,:,2]==-1)
    if mode=="full":hit=hit&(np.diff(j,axis=2)>0).all(2)
    idx=hit.argmax(1);closed=hit.any(1);a=np.arange(n)
    j2,j4=j[a,idx,1],j[a,idx,3]
    c4=c[a,idx,j4];c2=c[a,idx,j2]
    z=np.c_[closed,(idx*60+(j4+1)*step)/360.,flips[a,idx,3],
              (j2+1)*step/60.,(c4-c2)/np.maximum(c4,1e-20)]
    z[~closed]=0
    return z


def check():
    x=np.array([[[1.,1.,-1.,-1.,2.]]]);b=np.array([[4.]])
    z=scan(x,b,1,"full")
    assert z[0,1]==4/360 and z[0,2]==-1
    np.testing.assert_equal(z,scan(x[:,:,:4],b,1,"full"))
    a=np.array([[[1.,1.,-np.sqrt(2)]]])
    assert not scan(a,b,1,"full").any() and scan(a,b,1,"allow")[0,0]==1
    assert not scan(x,b*0,1,"all").any()


def parts(x,step):
    z=x.reshape(-1,7,60//step,step,5)
    o=z[:,:,:,0,0];c=z[:,:,:,-1,3]
    r=np.where(z[...,4].sum(3)>0,np.log(c)-np.log(o),0.)
    return r[:,1:],(r[:,:-1]**2).sum(2)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","allow","all")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(419,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=parts(x0,1);v=parts(x0,5)
        for k,r,st,mode in (("full",u,1,"full"),("allow",u,1,"allow"),("all",u,1,"all"),("coarse",v,5,"full")):
            hits[k][s]=scan(*r,st,mode)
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
