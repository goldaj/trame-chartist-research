"""H1-828: close on resynchronization of civil and activity words."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="6afd89ba060defe416e3938c63321a058f61015a"
def pack(p,g,step,first_only=False):
    n,w=p.shape
    out=np.zeros((n,5))
    civil=np.sign(np.round(np.diff(np.c_[np.zeros(n),p],axis=1),12))
    last=np.zeros(n); ng=np.zeros(n,int)
    symbols=np.zeros((n,3)); times=np.zeros((n,3),int)
    saw=np.zeros(n,bool)
    for k in range(w):
        live=np.flatnonzero(g[:,k]&(out[:,0]==0))
        s=np.sign(np.round(p[live,k]-last[live],12));last[live]=p[live,k]
        ng[live]+=1
        symbols[live,:2]=symbols[live,1:]; symbols[live,2]=s
        times[live,:2]=times[live,1:];times[live,2]=k
        if k<2:continue
        comparing=live[ng[live]>=3]
        eq=(symbols[comparing]==civil[comparing,k-2:k+1]).all(1)
        good=eq if first_only else eq&saw[comparing]
        r=comparing[good]
        out[r]=np.c_[np.ones(len(r)),np.full(len(r),(k+1)*step/60),civil[r,k],
                     ng[r]/(k+1),(k-2-times[r,0])*step/60]
        saw[comparing[~eq]]=True
    return out


def check():
    p=np.array([[1,2,1,3,2,4,3,5]],float)
    g=np.array([[0,1,0,1,0,1,1,1]],bool)
    z=pack(p,g,1)
    assert z[0,1]==8/60
    assert not pack(p[:,:7],g[:,:7],1)[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[p,[0]],np.c_[g,[True]],1))


def make(t,x,end):
    n=len(end)
    mats={k:np.zeros((n,5)) for k in ("full","coarse","first","even","lagged")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(90,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw[:,:60]>0).any(1)&(raw[:,60:]>0).any(1)
        p=np.log(z[:,61:,3])-np.log(z[:,[60],3])
        cut=np.median(raw[:,:60],axis=1)[:,None]
        gate=raw[:,60:]>cut
        mats["full"][s]=pack(p,gate,1)
        mats["first"][s]=pack(p,gate,1,True)
        mats["even"][s]=pack(p,np.broadcast_to(np.arange(30)%2==1,p.shape),1)
        mats["lagged"][s]=pack(p,raw[:,59:-1]>cut,1)
        rho=raw.reshape(-1,18,5).sum(2)
        mats["coarse"][s]=pack(p[:,4::5],rho[:,12:]>np.median(rho[:,:12],axis=1)[:,None],5)
    return mats,ok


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
    adj=ok[ii];pp={"base":q.copy()};counts={}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
            if name=="full":
                pp["global_"+label]=q.copy();pp["global_"+label][adj]=np.clip(q[adj]+.5*fit(qx,yy,train,ii[adj]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60),
                        median_extra_age_minutes=float(np.median(v[hit,4])*60),
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
