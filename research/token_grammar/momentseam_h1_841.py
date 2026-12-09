"""H1-841: first and second temporal moments disagree on normalized signed excursion cohorts."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="426b5d0811424222c3bfea5fa9669cecfca32cf0"
def scan(d,step,mode="full"):
    n,w=d.shape; out=np.zeros((n,5))
    a=np.sign(d) if mode=="unit" else d
    u=np.clip(a,0,None);v=np.clip(-a,0,None)
    uc=np.zeros((n,3));vc=uc.copy()
    lastA=np.zeros(n);lastB=lastA.copy()
    for k in range(w):
        j=k+1;p=np.array([1,j,j*j])
        uc+=u[:,k,None]*p;vc+=v[:,k,None]*p
        present=(uc[:,0]>0)&(vc[:,0]>0)
        U=np.divide(uc[:,1:],uc[:,[0]],out=np.zeros((n,2)),where=uc[:,[0]]>0)
        V=np.divide(vc[:,1:],vc[:,[0]],out=np.zeros((n,2)),where=vc[:,[0]]>0)
        z=np.round((U-V)/p[1:],12)
        A,B=np.sign(z).T
        hit=present&(A*B<0)&(out[:,0]==0)
        if mode!="first":hit&=(lastA*lastB>0)&(lastA*A>0)
        out[hit]=np.c_[np.ones(n),np.full(n,j*step/60),A,z][hit]
        lastA=np.where(present,A,0);lastB=np.where(present,B,0)
    return out


def pack(p,step,mode="full"):
    return scan(np.round(np.diff(p,axis=1,prepend=0.),12),step,mode)


def check():
    a=np.array([[-3,-3,1,-2,-3]])
    z=scan(a,1)
    assert z[0,1]==5/60 and z[0,2]==1 and abs(z[0,3]-.0909090909090909/5)<1e-12
    assert not scan(a[:,:4],1)[0,0]
    assert not scan(a,1,"unit")[0,0]
    np.testing.assert_array_equal(z,scan(np.c_[a,[3]],1))
    np.testing.assert_array_equal(z,scan(a/4,1))


def make(t,x,end):
    n=len(end);mats={k:np.zeros((n,5)) for k in ("full","coarse","first","unit")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw>0).any(1)
        p=np.log(z[:,1:,3])-np.log(z[:,[0],3])
        for k in ("full","first","unit"):mats[k][s]=pack(p,1,k)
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
                        median_relative_moment_spread=float(np.median(abs(v[hit,3]-v[hit,4]))) if hit.any() else None,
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
