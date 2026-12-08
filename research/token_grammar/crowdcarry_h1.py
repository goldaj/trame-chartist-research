"""Interaction of slow futures positioning and realized funding surprise."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.creditstate_d1 import apply,check as check_apply
from research.s3r_exotic.cotmargin_h1_272 import source as cot,arm,check_arms
from research.s3r_exotic.carrywedge_h1_245 import source as funding,arms,check_arms as check_funding,PIN,BTC_PIN
PROTOCOL="128978470d03d2aff93ce971459daf0a32747f67"
STEP=8*tr.H1
def series(o,b,e):
    x,a=arms(o,b,e);s,h=arms(o-STEP,b,e)
    return x["carrywedge"][:,1]/4,s["carrywedge"][:,1]/4,a&h
def check():
    check_apply();check_arms();check_funding()
    t=np.arange(100)*STEP
    p=np.sin(np.arange(100))*.001;o=np.array([t[70]+2*tr.H1])
    q=dict(zip(t,p)); r=q.copy()
    r[t[70]]+=.001;r[t[71]]-=.005
    a,b,u=series(o,q,r);assert u.all() and a[0]==1 and b[0]==0
    f,g,w=series(o-tr.H1,q,r);assert w.all() and f[0]==g[0]==0
    r[t[71]]*=100
    c,d,z=series(o,q,r);np.testing.assert_equal([a[0],b[0],u[0]],[c[0],d[0],z[0]])
def run(out):
    check();root=Path(".")
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    date,release,net,cot_pins=cot(root);btc,eth=funding(root);o=t-tr.H1
    a,b,fok=series(o,btc,eth);end=(o-2*tr.H1)//STEP*STEP
    age=(o-2*tr.H1-end)/STEP
    ix,z=arm(o,np.zeros(len(o)),date,release[1],net);ok=fok&(ix>=0)
    m=np.c_[z["clock"],age];c=z["cotmargin"][:,3]
    obs=dict(cross=np.c_[m,a,c,a*c],funding=np.c_[m,a],cot=np.c_[m,c],
             additive=np.c_[m,a,c],stale=np.c_[m,b,c,b*c],age=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or np.unique(ix[train]).size<12 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=apply(v,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      funding_pins=[PIN,BTC_PIN],cot_evidence_sha256=cot_pins,reference_sha256=ref,
      funding_coverage=int(fok.sum()),coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cot_editions=int(np.unique(ix[adj]).size),funding_editions=int(np.unique(end[adj]).size),
      interaction_changes_from_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
