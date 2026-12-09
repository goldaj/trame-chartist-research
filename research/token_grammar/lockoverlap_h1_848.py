"""H1-848: temporal overlap of price and volume episodes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="a29b2a8d71dc86a4bc17eb92ccd5959b7b86482c"
PATTERNS={"full":[1,3,2,0],"swapped":[2,3,1,0],"nested":[1,3,1,0]}
def scan(q,step,mode="full"):
    n,w=q.shape;out=np.zeros((n,5))
    codes=np.full((n,4),-1);ats=np.full((n,4),-1)
    target=PATTERNS[mode]
    for k in range(1,w):
        jump=q[:,k]!=q[:,k-1]
        codes[jump]=np.c_[codes[jump,1:],q[jump,k]]
        ats[jump]=np.c_[ats[jump,1:],np.full(jump.sum(),k)]
        hit=jump&(codes==target).all(1)&(out[:,0]==0)
        out[hit]=np.c_[np.ones(n),np.full(n,k*step/60),np.diff(ats,axis=1)*step/30][hit]
    return out


def check():
    a=np.array([[0,1,1,3,2,2,0]])
    z=scan(a,1)
    assert z[0,1]==6/60 and z[0,2]==2/30 and z[0,4]==2/30
    assert not scan(a[:,:-1],1)[0,0]
    assert not scan(np.array([[1,1,3,2,0]]),1)[0,0]
    assert scan(np.array([[0,1,3,1,0]]),1,"nested")[0,0]
    np.testing.assert_array_equal(z,scan(np.c_[a,[3]],1))


def qflags(c,v,step):
    j=np.arange(v.shape[1]-30//step-1,v.shape[1])
    p=np.round(c[:,j+1]-c[:,j-2],12)>0
    size=v[:,j]>np.median(v[:,j[:,None]-np.arange(5,0,-1)],axis=2)
    return p.astype(int)+2*size


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","swapped","nested")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(60,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw[:,-30:]>0).any(1)
        lp=np.log(z[:,:,3]);m=qflags(lp,raw,1)
        for mode in ("full","swapped","nested"):mat[mode][s]=scan(m,1,mode)
        mat["coarse"][s]=scan(qflags(lp[:,::5],raw.reshape(-1,12,5).sum(2),5),5)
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
                        median_overlap_min=float(np.median(v[hit,3]*30)) if hit.any() else None,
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
