"""H1-910: first strict empirical dominance reversal with a crossing in between."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="b7b4f3e417c117c90022a4d9919692a6a4d49678"
def glyph(x,step,mode):
    n,w=x.shape
    amp=np.abs(x);sg=np.sign(x)
    nup=np.zeros(n,int);ndn=nup.copy()
    sup=np.zeros(n);sdn=sup.copy()
    cu=np.zeros((n,w),int);cd=cu.copy()
    prior=np.zeros(n,int);mixed=np.zeros(n,bool)
    result=np.zeros((n,8))
    for j in range(w):
        p=x[:,j]>0;m=x[:,j]<0
        nup+=p;ndn+=m
        sup+=amp[:,j]*p;sdn+=amp[:,j]*m
        le=amp[:,j,None]<=amp
        cu+=le&p[:,None];cd+=le&m[:,None]
        # All candidate thresholds past this prefix are excluded from the statistic.
        dif=(cu[:,:j+1]*ndn[:,None]-cd[:,:j+1]*nup[:,None])
        lo=dif.min(1);hi=dif.max(1)
        good=(nup>=2)&(ndn>=2)
        sense=((hi<=0)&(lo<0)).astype(int)-((lo>=0)&(hi>0)).astype(int)
        delta=sup/np.maximum(nup,1)-sdn/np.maximum(ndn,1)
        if mode=="mean":sense=np.sign(np.where(abs(delta)>1e-12,delta,0)).astype(int)
        own=np.where(good,sense,0)
        mixed|=(lo<0)&(hi>0)&good
        if mode=="first":hit=(own!=0)
        elif mode=="mean":hit=own*prior<0
        else:hit=(own*prior<0)&mixed
        hit&=(result[:,0]==0)&(sg[:,j]!=0)
        den=np.maximum(nup*ndn,1)
        result[hit]=np.c_[np.ones(n),np.full(n,(j+1)*step/30),own,
            nup/np.maximum(nup+ndn,1),delta,lo/den,hi/den,mixed][hit]
        prior=np.where(own!=0,own,prior)
        mixed&=own==0
    return result


def check():
    x=np.array([[.1,.1,-.3,-.3,.9,-.03,-.03,.9]])
    f=glyph(x,1,"full")
    assert f[0,1]==8/30 and f[0,2]==1 and f[0,7]==1
    assert glyph(x,1,"mean")[0,1]==5/30
    assert not glyph(x[:,:7],1,"full").any()
    np.testing.assert_array_equal(f,glyph(np.c_[x,[-1]],1,"full"))
    a=glyph(np.array([[.2,-.2,.2,-.2,.2,-.2]]),1,"first")
    assert not a.any()


def fields(x,step):
    q=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=q[:,:,0,0];c=q[:,:,-1,3]
    h=q[:,:,:,1].max(2);l=q[:,:,:,2].min(2);v=q[:,:,:,4].sum(2)
    d=h-l
    return np.round(np.divide(c-o,d,out=np.zeros_like(d),where=(d>0)&(v>0)),12)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("full","coarse","first","mean")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for k in ("full","first","mean"):mat[k][s]=glyph(u,1,k)
        mat["coarse"][s]=glyph(fields(z,5),5,"full")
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
                        median_signed_mean_gap=float(np.median(v[hit,4])) if hit.any() else None,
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
