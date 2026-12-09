"""H1-829: simulated aggregation reversal using online contingency tables."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="54737207acf952fb863bb155f48a957df6780f19"
def det(tab):
    return tab[...,0,0]*tab[...,1,1]-tab[...,0,1]*tab[...,1,0]


def pack(sig,high,step,mode="full"):
    n,w=sig.shape
    out=np.zeros((n,5)); table=np.zeros((n,2,2,2),dtype=np.int16)
    for k in range(1,w):
        curr=sig[:,k];prev=sig[:,k-1]
        rows=np.flatnonzero((curr!=0)&(prev!=0)&(out[:,0]==0))
        st=(prev[rows]>0).astype(int) if mode!="parity" else np.full(len(rows),k%2)
        table[rows,st,(curr[rows]>0).astype(int),high[rows,k].astype(int)]+=1
        z=table[rows].astype(int)
        strata=z.sum((2,3))
        d=det(z); pool=z.sum(1); f=det(pool)
        enough=(strata>=3).all(1)&(z.sum(2)>0).all((1,2))&(z.sum(3)>0).all((1,2))
        agreed=d[:,0]*d[:,1]>0
        hit=enough&agreed
        if mode!="agreement":hit&=(d[:,0]*f<0)
        use=rows[hit]
        mass=strata[hit].sum(1)
        out[use]=np.c_[np.ones(len(use)),np.full(len(use),(k+1)*step/60),np.sign(f[hit]),
                       strata[hit,0]/mass,f[hit]/mass**2]
    return out


def check():
    z=np.array([[[9,11],[1,2]],[[8,1],[9,2]]])
    assert (det(z)>0).all() and det(z.sum(0))<0
    q=np.array([[[-1,-1],[-1,-1]]])
    assert det(q).tolist()==[0]
    assert not pack(np.ones((1,12)),np.zeros((1,12),bool),1)[0,0]


def make(t,x,end):
    n=len(end)
    mats={k:np.zeros((n,5)) for k in ("full","coarse","agreement","parity")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(119,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,:,4]
        ok[s]=(t[ix]==times).all(1)&(raw[:,:60]>0).any(1)&(raw[:,60:]>0).any(1)
        for step in (1,5):
            nref=60//step
            v=raw.reshape(-1,nref*2,step).sum(2)
            high=v[:,nref:]>np.median(v[:,:nref],axis=1)[:,None]
            sig=np.sign(z[:,step-1::step,3]-z[:,::step,0])[:,nref:]
            if step==1:
                for k in ("full","agreement","parity"):mats[k][s]=pack(sig,high,1,k)
            else:mats["coarse"][s]=pack(sig,high,5)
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
                        median_signed_det=float(np.median(v[hit,4])) if hit.any() else None,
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
