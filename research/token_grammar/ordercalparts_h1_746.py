"""H1-746: causal decomposition of the fixed ORDERCAL overlay."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="951c3f0acaa8b6ce1a85d25085c994fa530a9f83"
from research.token_grammar.ordercal_h1_743 import feature,fit,check as check_ordercal
def check():
    check_ordercal()
    f=np.arange(128,dtype=float);r=np.full(128,.25)
    a,_,_,_,_=fit(f,r,f)
    np.testing.assert_array_equal(a-r.mean(),np.zeros_like(r))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1;x,ok=source(ht,hx,end);f=feature(x)
    keys=("cross","level","shape")
    pred={k:q.copy() for k in ("base",*keys)}
    clipped={k:0 for k in keys};adj=np.zeros(len(t),bool);mo=tr.month(t);means=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(train)<720 or not ev.any():continue
        r=y[train]-q[train];c=r.mean()
        pv,*_=fit(f[train],r,np.r_[f[train],f[ev]])
        np.testing.assert_allclose(pv[:len(train)].mean(),c,atol=1e-14)
        a=pv[len(train):];adj|=ev;means.append(c)
        for k,r in (("cross",a),("level",c),("shape",a-c)):
            d=q[ev]+.5*r;clipped[k]+=int(((d<0)|(d>1)).sum())
            pred[k][ev]=np.clip(d,0,1)
    archive=Path("exotic743/a/private_predictions.npz")
    with np.load(archive,allow_pickle=False) as z:
        for i,j in (("t",t),("y",y),("prior",p),("base",q),("adjustable",adj),("cross",pred["cross"])):
            assert z[i].tobytes()==j.tobytes(),i
    risk={k:float(np.mean((v-y)**2)) for k,v in pred.items()}
    gains={k:risk["base"]-risk[k] for k in keys};gains["interaction"]=gains["cross"]-gains["level"]-gains["shape"]
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,archive_sha256=sha256(archive.read_bytes()).hexdigest(),
      ordercal_tool_sha256=sha256(Path("research/token_grammar/ordercal_h1_743.py").read_bytes()).hexdigest(),
      coverage=int(ok.sum()),adjustable=int(adj.sum()),clipped=clipped,brier_gains=gains,
      mean_train_shift=float(np.mean(means)),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
