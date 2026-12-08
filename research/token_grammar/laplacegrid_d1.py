"""D1-455: nonlinear decoding against causal TRAIN landmarks."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="d9dc44062998192a35e0194a593b340f3d151842"
def representation(x,train):
    q=np.flatnonzero(train)
    ix=q[np.linspace(0,len(q)-1,24).astype(int)]
    assert np.all(train[ix])
    c=x[ix];z=x[:,None,:]-c[None,:,:]
    d=abs(z).mean(2);e=(z*z).mean(2)
    return dict(cross=np.exp(-2*d),gaussian=np.exp(-2*e),distance=d,linear=x),len(np.unique(c,axis=0))
def fit_token(a):
    s=np.round(a[:,:,3]-a[:,:,0],12).reshape(-1,4,4)
    d=np.abs(s).sum(2)
    return np.divide(s.sum(2),d,out=np.zeros_like(d),where=d>0)
def check():
    x=np.arange(100,dtype=float)[:,None]
    t=np.arange(100)<40;e=~t
    b,k=representation(x,t)
    assert k==24 and b["cross"][0,0]==1 and b["cross"][40,0]<b["cross"][39,0]
    q=np.full(100,.5);y=np.arange(100)%2
    f=tr.fit(b["cross"],q,y,t,e);y[e]=10
    np.testing.assert_equal(f,tr.fit(b["cross"],q,y,t,e))
    ts=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=ts[[55]]
    f,a=source(ts,x,o-2*tr.H1);x[54,3]=8;y,b=source(ts,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);x=fit_token(a)
    pred={k:q.copy() for k in ("base","cross","gaussian","distance","linear")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);count=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        obs,k=representation(x,train);count.append(k)
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      min_unique_centres=min(count),mean_unique_centres=float(np.mean(count)),
      decisions_vs_linear=int(((pred["cross"]>p)!=(pred["linear"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
