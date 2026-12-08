"""H1-514: cross oil basis surprise with body and wick context."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.motifband_h1 import token,check as check_token
from research.s3r_exotic.oilbasis_h1_243 import source as oil_source,sym
PROTOCOL="118e8f1a202a99b29b3fa0a239886c8f22a75e45"
def macro(o,t,b,w):
    pub=t+10*tr.DAY
    ix=np.searchsorted(pub,o,side="right")-1
    j=np.maximum(ix,6);a=sym(b,w)[j[:,None]-np.arange(7)]
    ok=(ix>=6)&(o-pub[j]<=5*tr.DAY)
    z=np.sign(a[:,0]-np.median(a[:,1:6],axis=1));v=np.sign(a[:,1]-np.median(a[:,2:7],axis=1))
    return z,v,ok,j
def check():
    check_token();np.testing.assert_equal(sym(np.array([1.,0.]),np.array([-2.,0.])),[1.,0.])
    d=tr.DAY;t=np.arange(80)*d;b=np.sin(np.arange(80));w=np.cos(np.arange(80))
    o=np.array([45*d-1,45*d])
    a,z,k,j=macro(o,t,b,w)
    assert k.all() and j.tolist()==[34,35] and z[1]==a[0]
    b[36:]*=30;w[36:]*=25
    y,x,oo,kk=macro(o,t,b,w)
    np.testing.assert_equal((a,z,k,j),(y,x,oo,kk))
    assert not macro(o+10*d,t[:35],b[:35],w[:35])[2].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m=token(a)[:,:2]
    d,b,w,sha=oil_source(Path("."));z,v,mk,j=macro(t-tr.H1,d,b,w);ok&=mk
    ad=np.c_[m,z]
    obs=dict(cross=np.c_[ad,m*z[:,None]],lag=np.c_[ad,m*v[:,None]],additive=ad,ohlc=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or np.unique(j[train]).size<30 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      motifband_code_sha256=sha256(Path("research/token_grammar/motifband_h1.py").read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,oil_pins=sha,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_surprise_hours=int((z[adj]!=v[adj]).sum()),unique_quotes=int(np.unique(j[adj]).size),
      changed_vs_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
