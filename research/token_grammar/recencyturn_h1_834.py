"""H1-834: recency rotation after an exact reset."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="613cd5b8ac15add31cce4ed4db7c1dc939351b2c"
def scan(types,step,mode,cols=4):
    n,w=types.shape
    out=np.zeros((n,cols))
    first=np.full((n,4),w+1,dtype=int); last=first.copy()
    arm=np.full(n,w+1,dtype=int); rows=np.arange(n)
    for k in range(w):
        j=types[:,k]; exists=j>=0
        rv=rows[exists]; jv=j[exists]
        first[rv,jv]=np.minimum(first[rv,jv],k)
        last[rv,jv]=k
        ready=(first<=k).all(1)
        f=np.argsort(first,axis=1); l=np.argsort(last,axis=1)
        target=f[:,::-1] if mode=="reverse" else np.roll(f,-1,axis=1)
        hit=exists&ready&(out[:,0]==0)&(l==target).all(1)
        if mode!="noarm":hit&=arm<k
        elapsed=np.where(arm<k,(k-arm)*step/60,0)
        out[hit]=np.c_[np.ones(n),np.full(n,(k+2)*step/60),(j+1)/4,elapsed][hit]
        start=ready&(f==l).all(1)
        arm[start]=np.minimum(arm[start],k)
    return out


def pack(p,step,mode="full"):
    r=np.round(np.diff(p,axis=1,prepend=0.),12)
    types=np.where(r[:,1:]!=0,2*(r[:,1:]>0)+(abs(r[:,1:])>abs(r[:,:-1])),-1)
    return scan(types,step,mode)


def check():
    a=np.array([[0,1,2,3,0]])
    assert scan(a,1,"full")[0,1]==6/60
    assert not scan(a[:,:4],1,"full")[0,0]
    assert not scan(np.array([[0,1,2,3,3]]),1,"full")[0,0]
    np.testing.assert_array_equal(scan(a,1,"full"),scan(np.c_[a,[3]],1,"full"))


def make(t,x,end):
    n=len(end);mats={k:np.zeros((n,4)) for k in ("full","coarse","noarm","reverse")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw>0).any(1)
        p=np.log(z[:,1:,3])-np.log(z[:,[0],3])
        for k in ("full","noarm","reverse"):mats[k][s]=pack(p,1,k)
        mats["coarse"][s]=pack(p[:,4::5],5)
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
            pp[k]=q.copy()
            if c.any() and (train&closed).any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60) if hit.any() else None,
                        median_arm_delay_min=float(np.median(v[hit,3])*60) if hit.any() else None,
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
