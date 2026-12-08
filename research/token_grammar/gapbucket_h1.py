from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.lexicalgaps_h1 import encode,check as check_source
PROTOCOL="41757aae6dc6b205845a58f34c6737c51a0e7807"
def table(key,res):
    n=np.bincount(key,minlength=16)
    return np.bincount(key,weights=res-res.mean(),minlength=16)/(n+100)
def check():
    check_source()
    k=np.repeat(np.arange(4),100);r=np.repeat([-1,1,1,-1],100)
    np.testing.assert_equal(table(k,r)[:5],[-.5,.5,.5,-.5,0.])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    bz,bw=z>0,w>0
    key=bz@(1<<np.arange(4));rot=bw@(1<<np.arange(4))
    pred={k:q.copy() for k in ("base","cross","rotate","ridge","margins")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);linear=np.c_[m,bz]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        r=y[train]-tr.fit(m,q,y,train,train)
        g=tr.fit(m,q,y,train,ev)
        pred["margins"][ev]=g
        pred["ridge"][ev]=tr.fit(linear,q,y,train,ev)
        for label,k in (("cross",key),("rotate",rot)):
            pred[label][ev]=np.clip(g+.5*table(k[train],r)[k[ev]],0,1)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      keys=np.bincount(key[adj],minlength=16).tolist(),key_changes=int((key[adj]!=rot[adj]).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
