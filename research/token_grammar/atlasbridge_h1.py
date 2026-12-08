"""H1-518: fuse four exploration axes before decoding, rather than voting forecasts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar import lotsplit_h1,phaseweave_h1,negationclose_h1,oilcoast_h1
from research.s3r_exotic.binance_flows import load_flows,window
from research.s3r_exotic.oilbasis_h1_243 import source as oil_source
PROTOCOL="01f8ab8ff329a0803d5c58ac98b8d4a8d615483b"
def sync(a,b):
    return np.column_stack([a[:,i]*b[:,j] for i in range(4) for j in range(i+1,4)])
def channels(origin,ht,hx,tape,oil):
    h,ok=source(ht,hx,origin-tr.H1);v,k=window(origin-tr.H1,tape,16)
    a,z,_,_,g,*_=lotsplit_h1.encode(v)
    m,y,_,_=phaseweave_h1.semantic(h)
    l,u,*_=negationclose_h1.feature(h)
    s,_,v,j=oilcoast_h1.macro(origin,*oil)
    return np.c_[a,z,m,y,l,u,s],np.c_[z[:,0]-z[:,1],y[:,2],u[:,1],s],ok&k&g&v,j
def check():
    for m in (lotsplit_h1,phaseweave_h1,negationclose_h1,oilcoast_h1):m.check()
    a=np.array([[1.,-1.,1.,-1.],[-1.,1.,-1.,1.]])
    assert np.array_equal(a.mean(0),a[::-1].mean(0))
    assert np.any(sync(a,a)!=sync(a,a[::-1]))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);tape,src,bad=load_flows(Path("crossvenue02"));d,b,w,sha=oil_source(Path("."))
    ad,s,ok,j=channels(t-tr.H1,ht,hx,tape,(d,b,w))
    _,lag,g,_=channels(t-tr.H1-tr.DAY,ht,hx,tape,(d,b,w));ok&=g
    z,v=sync(s,s),sync(s,lag)
    obs=dict(cross=np.c_[ad,z],lag=np.c_[ad,v],additive=ad,no_oil=ad[:,:-1])
    assert ad.shape[1]==27 and obs["cross"].shape[1]==33
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or np.unique(j[train]).size<30 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      input_code_sha256={m.__name__:sha256(Path(m.__file__).read_bytes()).hexdigest() for m in (lotsplit_h1,phaseweave_h1,negationclose_h1,oilcoast_h1)},
      binance_archive_sha256=src,binance_bad_rows=bad,
      h1_sha256=tr.SOURCE,reference_sha256=ref,oil_pins=sha,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_interaction_hours=int((z[adj]!=v[adj]).any(1).sum()),unique_quotes=int(np.unique(j[adj]).size),
      changed_vs_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
