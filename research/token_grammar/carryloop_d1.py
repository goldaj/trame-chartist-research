"""D1-597: orientation of synchronized settled funding trajectories."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.carrywedge_h1_245 import source,STEP,PIN,BTC_PIN
PROTOCOL="81d873c28dd6542287aa9637fad285400377c507"
def pack(b,e):
    x=b-b[:,:1];y=e-e[:,:1]
    a=x[:,:-1]*y[:,1:];c=y[:,:-1]*x[:,1:]
    m=(abs(a)+abs(c)).sum(1)
    area=np.divide((a-c).sum(1),m,out=np.zeros(len(b)),where=m>0)
    u=np.diff(x,axis=1);v=np.diff(y,axis=1)
    turns=np.sign(np.round(u[:,:-1]*v[:,1:]-v[:,:-1]*u[:,1:],10)).mean(1)
    return np.c_[area,turns]
def measure(x,y):
    return np.c_[pack(x,y),pack(x[:,-4:],y[:,-4:])]
def encode(o,btc,eth):
    end=(o-2*tr.H1)//STEP*STEP
    want=end[:,None]-np.arange(11,-1,-1)*STEP
    levels=[np.array([[v.get(int(i),np.nan) for i in row] for row in want]) for v in (btc,eth)]
    ok=np.isfinite(levels).all((0,2))
    b,e=[1e4*np.where(ok[:,None],v,0) for v in levels]
    w,z=b[:,3:],e[:,3:]
    f=np.c_[*(np.clip(v,-20,20)/20 for v in (w[:,-1],z[:,-1],w.mean(1),z.mean(1),w[:,-1]-w[:,0],z[:,-1]-z[:,0])),
            np.minimum(abs(np.diff(w,axis=1)).sum(1),20)/20,np.minimum(abs(np.diff(z,axis=1)).sum(1),20)/20]
    return dict(cross=np.c_[f,measure(w,z)],lag=np.c_[f,measure(w,e[:,2:-1])],
                order=np.c_[f,measure(np.sort(w,axis=1),np.sort(z,axis=1))],margins=f),ok
def check():
    x=np.array([[0.,1.,1.,0.]]);y=np.array([[0.,0.,1.,1.]])
    u=pack(x,y);np.testing.assert_equal(u,[[1.,1.]])
    np.testing.assert_equal(pack(x+7,y-14),u)
    np.testing.assert_equal(pack(x[:,::-1],y[:,::-1]),-u)
    assert pack(np.sort(x,axis=1),np.sort(y,axis=1))[0,0]==0
    ts=np.arange(100)*STEP;b=dict.fromkeys(ts,0.);e=dict.fromkeys(ts,1.)
    o=np.array([ts[35]+2*tr.H1]);v,ok=encode(o,b,e);assert ok.all()
    e[ts[36]]=-1.;np.testing.assert_equal(encode(o,b,e)[0]["cross"],v["cross"])
    del e[ts[35]];assert not encode(o,b,e)[1].any()
def run(out):
    check();f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    obs,ok=encode(t-tr.DAY,*source(Path(".")));mo=tr.month(t);adj=np.zeros(len(t),bool)
    pred={k:q.copy() for k in ("base",*obs)}
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,eth_pin=PIN,btc_pin=BTC_PIN,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      zero_area={k:int((v[adj,-4]==0).sum()) for k,v in obs.items() if k!="margins"},
      changed_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
