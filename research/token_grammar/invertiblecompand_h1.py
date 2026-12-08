from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="db4e73e1347e371f8d4a43eb214a9e49d6155c65"
from research.token_grammar.copulashift_h1 import encode,check as check_base
def root(x):return np.sign(x)*np.sqrt(abs(x))
def check():
    check_base()
    x=np.array([-1.,-.6,-.1,0.,.1,.6,1.])
    np.testing.assert_allclose(np.sign(root(x))*root(x)**2,x,atol=1e-14)
    np.testing.assert_allclose(np.cbrt(x**3),x,atol=1e-14)
    assert (np.diff(root(x))>0).all()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    x=np.c_[m,z];rx=root(x);obs=dict(cross=rx,cubic=x**3,original=x)
    pred={k:q.copy() for k in ("base",*obs,"affine")};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
        mu=x[train].mean(0);d=x[train].std(0)
        s=np.divide(rx[train].std(0),d,out=np.ones_like(d),where=d>1e-14)
        pred["affine"][ev]=tr.fit(mu+s*(x-mu),q,y,train,ev)

    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      max_inverse_error=float(abs(np.sign(rx)*rx**2-x).max()),
      decisions_vs_original=int(((pred["cross"]>p)!=(pred["original"]>p)).sum()),
      decisions_vs_affine=int(((pred["cross"]>p)!=(pred["affine"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
