"""Pair ETH/BTC rotation and conservatively delayed futures crowding."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.creditstate_d1 import apply,check as check_apply
from research.s3r_exotic.cotmargin_h1_272 import source,arm,check_arms
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="bee1f0d4be6e70ec54c07772b0e1876400ac6b86"
def ethdata(o,et,ep):
    want=o[:,None]-tr.H1*np.arange(49,0,-1)
    ix=np.minimum(np.searchsorted(et,want),len(et)-1)
    ok=(et[ix]==want).all(1);s=np.sign(np.diff(ep[ix],axis=1))
    return s[:,24:].mean(1),s[:,:24].mean(1),ok
def check():
    check_apply();check_arms()
    ts=np.arange(100)*tr.H1
    x=np.arange(100,dtype=float);o=ts[[60]]
    a,b,u=ethdata(o,ts,x);assert u.all() and a[0]==b[0]==1
    x[60:]*=-40
    c,d,v=ethdata(o,ts,x);assert v.all() and a[0]==c[0] and b[0]==d[0]
    assert not ethdata(o,ts[1:40],x[1:40])[2].any()
def run(out):
    check();root=Path(".");date,release,net,cot_pins=source(root)
    tape={};pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    assert sorted(pins)==MONTHS
    for m in MONTHS:
        info,v=load_month(Path("ethphase_sources"),m,False)
        assert info["sha256"]==pins[m] and not tape.keys()&v.keys()
        tape.update(v)
    et=np.array(sorted(tape));ep=np.array([tape[k] for k in et])
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    o=t-tr.DAY;a,b,eok=ethdata(o,et,ep)
    ix,z=arm(o,np.zeros(len(o)),date,release[1],net);ok=eok&(ix>=0)
    m=z["clock"];c=z["cotmargin"][:,3]
    obs=dict(cross=np.c_[m,a,c,a*c],eth=np.c_[m,a],cot=np.c_[m,c],
             additive=np.c_[m,a,c],stale=np.c_[m,b,c,b*c],age=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or np.unique(ix[train]).size<12 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=apply(v,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      eth_evidence_sha256=pins,cot_evidence_sha256=cot_pins,reference_sha256=ref,
      eth_coverage=int(eok.sum()),coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cot_editions=int(np.unique(ix[adj]).size),mean_sign_difference=float(abs(a[adj]-b[adj]).mean()),
      interaction_changes_from_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
