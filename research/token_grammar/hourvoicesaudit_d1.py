"""Attribute the nominal HOURVOICES gain without any parameter retuning."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr,grammarpick_h1 as gp
from research.token_grammar.wickchoir import summary
from research.token_grammar.hourvoices_d1 import windows,check
PROTOCOL="4d3c81decb2fc9ff83bdf1454a2ad5b2680b5322"

def apply(t,y,q,ok,obs):
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    return pred,adj

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    hd,href=tr.hourly(Path("."),54)
    ht,hy,hp,hq=(hd[x] for x in ("t","y","prior","cut"))
    pool,_,refs,_=gp.inventory(ht,hy,hp,hq)
    assert len(refs)==41 and refs==json.loads(Path("exotic420/a/metrics.json").read_text())["accepted_cycles"]
    vote=pool[:,1:]>hp[:,None];cent=(hq>hp)
    dissent=(vote!=cent[:,None]).mean(1)
    sign=2*(vote.mean(1)>.5).astype(int)-1
    i,ii=windows(ht,t-tr.DAY);j,jj=windows(ht,t-8*tr.DAY)
    def x(idx):
        v=dissent[idx];return np.c_[sign[idx].mean(1),(v>.10).mean(1),v.mean(1)]
    marg=x(i)
    orig,_=apply(t,y,q,ii,{"old":marg})
    historical=np.load("daily352/a/private_predictions.npz")
    np.testing.assert_array_equal(t,historical["t"])
    np.testing.assert_array_equal(orig["old"],historical["margins"])
    ok=ii&jj
    obs=dict(cross=marg,stale=x(j),cut_mean=(2*cent[i].mean(1)-1)[:,None],dissent=marg[:,1:])
    pred,adj=apply(t,y,q,ok,obs)
    g=(q>p)==y; h=(pred["cross"]>p)==y
    by_year=t.astype("datetime64[s]").astype("datetime64[Y]")
    repair={str(z):[int((~g&h&(by_year==z)).sum()),int((g&~h&(by_year==z)).sum())] for z in np.unique(by_year)}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,hourly_reference_sha256=href,hourly_pool_n=len(refs),
      coverage=int(ok.sum()),original_coverage=int(ii.sum()),adjustable=int(adj.sum()),
      exact_original_replay=True, repairs_and_breaks_by_year=repair,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
