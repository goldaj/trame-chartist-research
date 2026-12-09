"""H1-838: leader reversal in alternating rising/falling amplitude subsequences."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="70a12246a6da53fb2304b9c2f0eb7d4fabdb20"
def scan(d,step,mode="full"):
    n,w=d.shape;out=np.zeros((n,5))
    up=np.zeros((n,w),dtype=int); dn=up.copy()
    ug=np.zeros(n,dtype=int);dg=ug.copy();last=ug.copy()
    sign=np.sign(d);amp=abs(d)
    for k in range(w):
        a,b=max(0,k-1) if mode=="adjacent" else 0,k
        nonzero=sign[:,k]!=0
        if k:
            opp=sign[:,a:b]*sign[:,k,None]<0
            smaller=amp[:,a:b]<amp[:,k,None]
            larger=amp[:,a:b]>amp[:,k,None]
            up[:,k]=nonzero*(1+(up[:,a:b]*opp*smaller).max(1))
            dn[:,k]=nonzero*(1+(dn[:,a:b]*opp*larger).max(1))
        else:
            up[:,k]=nonzero
            dn[:,k]=nonzero
        ug=np.maximum(ug,up[:,k]);dg=np.maximum(dg,dn[:,k])
        leader=np.sign(ug-dg)
        hit=(np.minimum(ug,dg)>=3)&(out[:,0]==0)
        if mode=="tie":
            hit&=leader==0
        else:
            hit&=last*leader<0
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)*step/60),leader,ug*step/30,dg*step/30][hit]
        last=np.where(leader!=0,leader,last)
    return out


def pack(p,step,mode="full"):
    return scan(np.round(np.diff(p,axis=1,prepend=0.),12),step,mode)


def check():
    a=np.array([[1,-2,3,-2.5,2,-1.5]])
    z=scan(a,1)
    assert z[0,1]==6/60 and z[0,2]==-1 and z[0,3]==3/30 and z[0,4]==4/30
    assert not scan(a[:,:5],1)[0,0]
    assert scan(a,1,"tie")[0,1]==5/60
    np.testing.assert_array_equal(z,scan(np.c_[a,[3]],1))
    needle=np.array([[1,-2,.1,3,-2.5,2,-1.5]])
    assert scan(needle,1)[0,0] and not scan(needle,1,"adjacent")[0,0]


def make(t,x,end):
    n=len(end);mats={k:np.zeros((n,5)) for k in ("full","coarse","tie","adjacent")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw>0).any(1)
        p=np.log(z[:,1:,3])-np.log(z[:,[0],3])
        for k in ("full","tie","adjacent"):mats[k][s]=pack(p,1,k)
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
                        median_abs_chain_gap=float(np.median(abs(v[hit,3]-v[hit,4])*30/(5 if name=="coarse" else 1))) if hit.any() else None,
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
