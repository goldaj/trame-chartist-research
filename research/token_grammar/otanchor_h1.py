"""H1-529: intra-clause transport between polarities."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="0dfcd98186743df4b58fe5a000263f400f9cd769"
def costs(z):
    p=np.maximum(z,0);n=np.maximum(-z,0)
    pm=p.sum(2);nm=n.sum(2);both=(pm>0)&(nm>0)
    q=np.cumsum(p,2)[:,:,:3]/np.where(pm>0,pm,1)[:,:,None]-np.cumsum(n,2)[:,:,:3]/np.where(nm>0,nm,1)[:,:,None]
    return np.round(abs(q).mean(2)*both,12),np.round(q.mean(2)*both,12),both
def pack(z):
    w,s,b=costs(z)
    return np.c_[w.mean(1),s.mean(1),w[:,-1],s[:,-1],b.mean(1)]
def semantic(a):
    s=np.round(a[:,:,3]-a[:,:,0],12).reshape(-1,4,4);d=abs(s).sum(2)
    m=np.divide(s.sum(2),d,out=np.zeros_like(d),where=d>0)
    return m,pack(s),pack(s[:,:,[0,2,1,3]])
def check():
    a=np.array([[[1.,1.,-1.,-1.]]]);b=a[:,:,[0,2,1,3]]
    assert a.sum()==b.sum()
    np.testing.assert_allclose(costs(a)[0],[[2/3]],atol=1e-12)
    np.testing.assert_allclose(costs(b)[0],[[1/3]],atol=1e-12)
    assert not pack(np.ones_like(a)).any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,w=semantic(a)
    obs=dict(cross=np.c_[m,z],swap=np.c_[m,w],signed=np.c_[m,z[:,[1,3,4]]],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      distance_change=int(np.any(abs(z[adj][:,[0,2]]-w[adj][:,[0,2]])>1e-12,axis=1).sum()),
      mean_active=float(z[adj,4].mean()),
      actual_mean_distance=float(z[adj,0].mean()),swap_mean_distance=float(w[adj,0].mean()),
      decisions_vs_signed=int(((pred["cross"]>p)!=(pred["signed"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
