"""D1-457: futures positioning chooses the textual surface."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.creditstate_d1 import apply,check as check_apply
from research.s3r_exotic.cotmargin_h1_272 import source,arm,check_arms
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.s3r_exotic.cotmargin_h1_272 import parse
PROTOCOL="32c845a30f8a04ebeff0535bf3435d351f376b66"
def ratios(d):
    pp=np.sign(np.round(d,12))
    s=np.where(pp[:,0]==pp[:,1],pp[:,0],0)
    net=np.sign(np.round(d[:,0]-d[:,1],12))
    return np.c_[s,(s>0)*net,(s<0)*net]
def check():
    check_apply();check_arms()
    d=np.array([[.3,.1],[-.1,-.3]])
    np.testing.assert_allclose(d[:,0]-d[:,1],[.2,.2])
    np.testing.assert_equal(ratios(d),[[1,1,0],[-1,0,1]])
def run(out):
    check();root=Path(".");date,release,net,cot_pins=source(root)
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    raw=(root/"cot_sources/cme_133741_pre2022.json").read_bytes()
    tape=parse(raw)
    x=np.array([(l/n,s/n) for n,l,s in tape.values()])
    np.testing.assert_allclose(x[:,0]-x[:,1],net,atol=1e-14)
    ix,z=arm(t-tr.DAY,np.zeros(len(t)),date,release[1],net);ok=ix>=0
    k=np.maximum(ix,2)
    d=x[k]-x[k-1];old=x[k-1]-x[k-2]
    m=np.c_[z["clock"],net[k],net[k]-net[k-1],d.sum(1)]
    u,v=ratios(d),ratios(old)
    obs=dict(cross=np.c_[m,u],lag=np.c_[m,v],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or np.unique(ix[train]).size<12 or not ev.any(): continue
        adj|=ev
        for kn,features in obs.items(): pred[kn][ev]=apply(features,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,cot_evidence_sha256=cot_pins,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),cot_editions=int(np.unique(ix[adj]).size),
      differing_word_vs_lag=int((u[adj]!=v[adj]).any(1).sum()),
      decisions_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
