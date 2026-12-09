"""H1-825: first disagreement with anchored residence after agreement."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="d696904710c58759b2c629541fbb888cf30a716b"
def pack(p,v,step,first_only=False):
    n,w=p.shape
    out=np.zeros((n,5))
    side=np.zeros(n,dtype=int)
    sg=np.sign(p);mass=v.cumsum(1);votes=(v*sg).cumsum(1)
    peak=np.maximum.accumulate(abs(p),axis=1)
    for k in range(2,w):
        curr=sg[:,k]
        majority=np.sign(votes[:,k])
        oppose=curr*majority<0
        hit=(out[:,0]==0)&oppose
        if not first_only:hit&=(majority==side)
        r=np.flatnonzero(hit)
        out[r]=np.c_[np.ones(len(r)),np.full(len(r),(k+1)*step/60),curr[r],
                     votes[r,k]/mass[r,k],p[r,k]/peak[r,k]]
        add=(side==0)&(curr==majority)&(curr!=0)
        side[add]=curr[add]
    return out


def check():
    p=np.array([[1,2,1,-1,3]],float);v=np.ones_like(p)
    x=pack(p,v,1)
    assert x[0,1]==4/60 and x[0,2]==-1
    np.testing.assert_array_equal(x,pack(np.c_[p,[15]],np.c_[v,[1]],1))
    z=np.array([[1,1,-1,-1]],float)
    assert not pack(z,np.ones_like(z),1)[0,0] and pack(z,np.ones_like(z),1,True)[0,1]==3/60


def make(t,x,end):
    n=len(end)
    mats={k:np.zeros((n,5)) for k in ("full","coarse","first","volume")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw>0).any(1)
        p=np.round(np.log(z[:,1:,3])-np.log(z[:,[0],3]),12)
        u=np.ones_like(raw)
        mats["full"][s]=pack(p,u,1)
        mats["first"][s]=pack(p,u,1,True)
        mats["volume"][s]=pack(p,raw,1)
        mats["coarse"][s]=pack(p[:,4::5],u[:,4::5],5)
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
                        median_signed_excursion=float(np.median(v[hit,4])),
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
