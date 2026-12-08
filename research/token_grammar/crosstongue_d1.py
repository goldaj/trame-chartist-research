"""D1-428: use opposite USD/EUR close signs as word delimiters."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary,bars
from research.s3r_d1.euroview import native
PROTOCOL="c7ae30ea45feee3639062ff05019ec4533c041c6"
def aligned(t,usd,eur):
    grid=t[:,None]-tr.DAY*np.arange(17,0,-1)
    p=np.array([[usd.get(x,np.nan) for x in line] for line in grid])
    q=np.array([[eur.get(x,np.nan) for x in line] for line in grid])
    ok=np.isfinite(p).all(1)&np.isfinite(q).all(1)
    return np.sign(np.diff(np.where(ok[:,None],p,0),axis=1)),np.sign(np.diff(np.where(ok[:,None],q,0),axis=1)),ok
def word(u,v):
    marks=np.flatnonzero(u*v<0);n=len(marks)
    if n<2:a=b=c=0
    else:
        start,end=marks[-2:];a=(end-start)/16;b=u[end]
        x=u[start+1:end];c=x.sum()/max(1,len(x))
    return np.array([a,b,c,(15-marks[-1])/16 if n else 0.,float(n>0)]),n
def pack(u,v):
    out=[word(a,b) for a,b in zip(u,v)]
    return np.array([x[0] for x in out]),np.array([x[1] for x in out])
def check():
    u=np.ones(16);v=u.copy();v[[1,4]]=-1
    a,n=word(u,v);assert n==2 and a.tolist()==[3/16,1,1,11/16,1]
    q=np.roll(v,1);b,k=word(u,q);assert k==n and np.any(a!=b)
    q=u.copy();q[9]=-1;v,n=word(u,q);assert n==1 and v.tolist()==[0,0,0,6/16,1]
    d=tr.DAY;tape={i*d:10+i for i in range(10,40)}
    g=np.array([35*d]);u,v,ok=aligned(g,tape,tape);assert ok.all()
    tape[35*d]=500;a,b,k=aligned(g,tape,tape);assert k.all();np.testing.assert_equal((u,v),(a,b))
    del tape[25*d];assert not aligned(g,tape,tape)[2].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);day,z=bars(ht,hx,tr.DAY,tr.H1);usd=dict(zip(day,z[:,3]))
    eur={};sources={}
    for year in range(2016,2022):
        m,v=native(Path("euroview_sources"),year,False)
        assert not eur.keys()&v.keys();eur.update(v);sources[year]=m
    u,v,ok=aligned(t-tr.DAY,usd,eur);a,n=pack(u,v);b,lag=pack(u,np.roll(v,4,axis=1))
    m=np.c_[u.mean(1),v.mean(1),u[:,-1],v[:,-1]]
    obs=dict(cross=np.c_[m,a],phase=np.c_[m,b],count=np.c_[m,n/16],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,eur_sources=sources,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      boundary_mean={k:float(w[adj].mean()) for k,w in (("current",n),("phase",lag))},
      closed_clause={k:int((w[adj]>=2).sum()) for k,w in (("current",n),("phase",lag))},
      no_boundary={k:int((w[adj]==0).sum()) for k,w in (("current",n),("phase",lag))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
