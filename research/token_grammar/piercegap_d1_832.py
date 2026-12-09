"""D1-832: body intervals need three levels but full ranges need <=2."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="a5a64f76e47e5e090506821a3995900f9a0f2050"

def pierce(lo,hi,keep):
    pts=[];valid=keep
    for _ in range(3):
        q=np.where(valid,hi,np.inf).min(1)
        pts.append(q)
        valid=valid&(lo>q[:,None])
    v=np.stack(pts,1)
    return np.isfinite(v).sum(1),v

def seal(x,step):
    lo,hi,bl,bh,last,keep=x
    n,m=lo.shape
    out={k:np.zeros((n,9)) for k in ("full","body","halo")}
    votes=keep.cumsum(1)
    for j in range(2,m):
        sl=slice(0,j+1);a=keep[:,sl]
        nc,bc=pierce(bl[:,sl],bh[:,sl],a)
        nh,hc=pierce(lo[:,sl],hi[:,sl],a)
        for k,r,p in (("full",(nc==3)&(nh<=2),bc),("body",nc==3,bc),("halo",nh==3,hc)):
            chosen=r&(votes[:,j]>=3)&(out[k][:,0]==0)
            if chosen.any():
                present=a[chosen]
                maxhi=np.where(present,hi[chosen,:j+1],-np.inf).max(1)
                minlo=np.where(present,lo[chosen,:j+1],np.inf).min(1)
                scale=np.maximum(maxhi-minlo,1e-12)
                gaps=np.diff(p[chosen],axis=1)/scale[:,None]
                count=votes[chosen,j]
                out[k][chosen]=np.c_[np.ones(len(count)),np.full(len(count),(j+1)*step/360),
                                      nc[chosen]/3,nh[chosen]/3,gaps,last[chosen,j],
                                      count/(j+1),np.sum(a[chosen,:],1)/(60/step)]
    return out

def check():
    lo=np.array([[0,1,2.]]);hi=np.array([[3,4,5.]])
    bl=np.array([[0,2,4.]]);bh=np.array([[1,3,5.]])
    k=np.ones_like(lo,bool);x=(lo,hi,bl,bh,lo,k)
    r=seal(x,1)
    assert r["full"][0,1]==3/360 and r["full"][0,3]==1/3 and not r["halo"].any()
    assert not seal(tuple(z[:,:2] for z in x),1)["full"].any()
    np.testing.assert_array_equal(r["full"],seal(tuple(np.c_[z,z[:,0]] for z in x),1)["full"])
    assert pierce(np.array([[0,1]]),np.array([[1,2]]),np.ones((1,2),bool))[0][0]==1
    rnd=np.random.default_rng(20261209).integers(0,9,(60,5,2))
    p=rnd.min(2);q=rnd.max(2)
    n,_=pierce(p,q,np.ones_like(p,bool))
    for a,b,v in zip(p,q,n):
        endpoints=np.unique(np.r_[a,b])
        minimum=next((k for k in range(1,4) if any(all(any(lo<=j<=hi for j in s) for lo,hi in zip(a,b))
                         for s in combinations(endpoints,k))),3)
        assert v==minimum

def fields(x,step):
    q=x.reshape(len(x),6,60//step,step,5)
    o=q[:,:,:,0,0];c=q[:,:,:,-1,3]
    h=q[:,:,:,:,1].max(3);l=q[:,:,:,:,2].min(3)
    v=q[:,:,:,:,4].sum(3);a=o[:,:,:1];d=h-l
    good=(v>0)&(d>=0)&(a>0)
    rel=lambda w:np.divide(w-a,a,out=np.zeros_like(w),where=a>0)
    b=np.divide(c-o,d,out=np.zeros_like(d),where=good&(d>0))
    return tuple(z.reshape(-1,60//step) for z in (rel(l),rel(h),rel(np.minimum(o,c)),
                 rel(np.maximum(o,c)),b,good))

def forms(ts,x,end):
    hits={k:np.zeros((len(end),9)) for k in ("full","coarse","body","halo")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=seal(fields(x0,1),1)
        u["coarse"]=seal(fields(x0,5),5)["full"]
        for k,r in u.items():
            z=r.reshape(len(x0),6,9);flag=z[:,:,0]>0
            j=flag.argmax(1);f=z[np.arange(len(z)),j]
            f[:,1]+=j/6
            f[~flag.any(1)]=0
            hits[k][s]=f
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
