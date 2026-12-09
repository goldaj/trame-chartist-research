"""H1-767: nonlinear capacity grid on fixed rank-concordance tokens."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr

from research.token_grammar.wickchoir import read,summary
from research.token_grammar.muxboost_d1_682 import boost,xorcheck
from research.token_grammar.rankfray_h1_762 import arms,check
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="a73cadb1cd874e3281fb33214ecbe9611c16f61a"
def run(out):
    xorcheck()
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs,_,_=arms(x);v=fs['cross']
    pred={k:q.copy() for k in ("base","cross","ridge","depth2_32","depth1_8","depth1_32")};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True
        adj|=ev
        pred["ridge"][ev]=tr.fit(v,q,y,train,ev)
        for depth in (1,2):
            for step,result in boost(v,q,y,train,ev,depth).items():
                name="cross" if (depth,step)==(2,8) else f"depth{depth}_{step}"
                pred[name][ev]=result
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      leaves_per_learner={str(d):2**d for d in (1,2)},maximum_leaves_per_ensemble={f"{d}_{s}":(2**d)*s for d in (1,2) for s in (8,32)},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


