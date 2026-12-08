"""Replicate the frozen directional loss on D1-362's cross-market signals."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.dirhinge_h1 import hinge,check as check_loss
from research.token_grammar.suturevenue_d1 import gather,load,pair,model,check,SEED
PROTOCOL="87a9cd30b25fcd0c1aaf979b69201feb7f71d215"

def run(out):
    check();check_loss();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bt,bx,src=load(Path("crossvenue02"))
    a,ma=gather(ht,hx,t-tr.DAY);b,mb=gather(bt,bx,t-tr.DAY)
    ok=ma&mb; assert ok.sum()==1562
    over,ctr,agree=pair(a,b)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    s=model(over,ctr,.85);w=model(over[:,ii],ctr[:,ii],.85)
    m=np.c_[over.mean(1),over[:,-1],ctr.mean(1),ctr[:,-1],1-agree.mean(1)]
    f,g=np.c_[m,s],np.c_[m,w]
    pred={k:q.copy() for k in ("base","cross","permuted","margins","ridge","ridge_margins")}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,r in (("cross",f),("permuted",g),("margins",m)):
            pred[k][ev]=hinge(r,q,p,y,train,ev,True)
        pred["ridge"][ev]=tr.fit(f,q,y,train,ev)
        pred["ridge_margins"][ev]=tr.fit(m,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    original=Path("daily362/a/private_predictions.npz")
    with np.load(original) as a:
        np.testing.assert_equal(a["cross"],pred["ridge"])
        np.testing.assert_equal(a["margins"],pred["ridge_margins"])
        np.testing.assert_equal(a["adjustable"],adj)
    changes={}
    for k,v in pred.items():
        prev=(q>p)==y;new=(v>p)==y
        changes[k]=dict(repairs=int((~prev&new).sum()),harms=int((prev&~new).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=sha256(original.read_bytes()).hexdigest(),h1_sha256=tr.SOURCE,reference_sha256=ref,
      binance_archive_sha256=src,coverage=int(ok.sum()),adjustable=int(adj.sum()),changes=changes,
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
