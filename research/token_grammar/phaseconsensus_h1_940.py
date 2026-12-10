"""H1-940: phase consensus after ambiguity."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="78eaec040973594da787689e11fd70b7e73f422cdc46324bf4b424babe9bed44"

from itertools import product
from research.trame_parallel.gram_phaseconsensus import token

def make_tokens(x,clock=None):
    n,w=x.shape
    out={k:np.zeros((n,7)) for k in ("event","duration","statistics","clock")}
    t=np.zeros((n,4),int);idx=np.arange(n)
    motif=np.array([1,1,-1,-1])
    for k in range(w):
        v=x[:,k,None]
        old=t==t.min(1,keepdims=True)
        a=np.roll(t+(v!=motif),1,axis=1)
        t=np.where(v==0,t+1,np.minimum(t+1,a))
        s=np.sort(t);p=t.argmin(1)
        g=np.c_[np.ones(n),np.full(n,(k+1)/12),np.sin(.5*np.pi*p),np.cos(.5*np.pi*p),
                s[:,0]/(k+1),(s[:,1]-s[:,0])/(k+1),old.sum(1)/4]
        if clock is not None:
            vclock=clock==k+1;out["clock"][vclock]=g[vclock]
            continue
        yes=(k>=3)&(out["event"][:,0]==0)&(old.sum(1)>1)&(s[:,0]<s[:,1])
        out["event"][yes]=g[yes]
        out["duration"][yes,:2]=g[yes,:2]
        out["statistics"][yes,:5]=np.c_[g[:,:2],x[:,k],(x[:,:k+1]>0).mean(1),
                                  (x[:,1:k+1]!=x[:,:k]).sum(1)/max(1,k)][yes]
    return out

def check():
    x=np.array(list(product((-1,1),repeat=9)))
    g=make_tokens(x)["event"]
    seen={}
    for s,a in zip(x,g):
        t=token(s.tolist())
        assert (t is not None)==bool(a[0])
        if t:
            np.testing.assert_allclose(a,[1,t["length"]/12,np.sin(.5*np.pi*t["phase"]),np.cos(.5*np.pi*t["phase"]),t["cost"],t["margin"],t["earlier_alternatives"]/4])
        dt=round(12*a[1])
        if dt in (0,9):seen.setdefault(tuple(s[-5:]),set()).add(dt)
    assert any(v=={0,9} for v in seen.values()),"short-suffix witness absent"
    z=np.array([[-1,-1,-1,-1,-1,-1,1,1,1],[-1,-1,-1,-1,-1,-1,0,1,1]])
    np.testing.assert_array_equal(make_tokens(z)["event"],make_tokens(np.c_[z,[1,-1]])["event"])

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("event","duration","statistics","clock")}
    ok=np.zeros(n,bool)
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(11,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        for k,v in make_tokens(np.sign(z[:,:,3]-z[:,:,0])).items():mat[k][s]=v
    return mat,ok

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(ht,hx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    rng=np.random.default_rng(20261210)
    dur=np.rint(12*mat["event"][rich,1]).astype(int)
    rng_draw=dur[rng.integers(len(dur),size=len(ts))]
    for a0 in range(0,len(ts),2048):
        s=slice(a0,a0+2048)
        want=end[s,None]-tr.H1*np.arange(11,-1,-1)
        ix0=np.minimum(np.searchsorted(ht,want),len(ht)-1);z=hx[ix0]
        mat["clock"][s]=make_tokens(np.sign(z[:,:,3]-z[:,:,0]),rng_draw[s])["clock"]
    adj=ok[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("event_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_hours=float(np.median(v[hit,1])*12) if hit.any() else None,
                        
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["event"][ii,0]>0)
    overlap=primary&(mat["clock"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    correct=(pp["cross"]>p)==y; refok=(q>p)==y
    result["decision_changes"]={"repairs":int((correct&~refok).sum()),"degradations":int((~correct&refok).sum())}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
