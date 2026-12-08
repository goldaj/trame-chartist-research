"""D1-445: robust Huber decoding with identical information."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="7b9635563abf176c0947c2206fc2de69b5ecfa50"
def model(x,q,y,trn,test,delta):
    z=x[trn];mu=z.mean(0);sd=z.std(0);sd=np.where(sd>1e-12,sd,1)
    z=(z-mu)/sd;r=y[trn]-q[trn]; beta=np.zeros(x.shape[1])
    reg=len(z)*.01*np.eye(len(beta))
    for _ in range(20):
        e=r-z@beta
        w=np.minimum(1,delta/np.maximum(abs(e),1e-14))
        beta=np.linalg.solve((z.T*w)@z+reg,z.T@(w*r))
    assert np.isfinite(beta).all()
    return np.clip(q[test]+.5*((x[test]-mu)/sd)@beta,0,1),float((w<1).mean())
def fit_token(a):
    s=np.round(a[:,:,3]-a[:,:,0],12).reshape(-1,4,4)
    d=np.abs(s).sum(2)
    return np.divide(s.sum(2),d,out=np.zeros_like(d),where=d>0)
def check():
    x=np.arange(21,dtype=float)[:,None];q=np.full(21,.5);y=q.copy();y[:19]=q[:19]+.002*x[:19,0];y[19]=10
    trn=np.arange(21)<20;test=~trn
    f,_=model(x,q,y,trn,test,.15)
    g,_=model(x,q,y,trn,test,np.inf);assert abs(f[0]-.5)<abs(g[0]-.5)
    y[-1]=100.;np.testing.assert_equal(f,model(x,q,y,trn,test,.15)[0])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);x=fit_token(a)
    params={"cross":.4,"short":.15,"squared":np.inf}
    pred={k:q.copy() for k in ("base","ridge",*params)};adj=np.zeros(len(t),bool);mo=tr.month(t);weights={k:[] for k in params}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,de in params.items():
            pred[kn][ev],w=model(x,q,y,train,ev,de);weights[kn].append(w)
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mean_downweights={k:float(np.mean(v)) for k,v in weights.items()},
      decisions_vs_squared=int(((pred["cross"]>p)!=(pred["squared"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
