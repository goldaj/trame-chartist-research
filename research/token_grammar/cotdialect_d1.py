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
PROTOCOL="890819e22073832572583e6cb4831bc4caa6765f"
from research.token_grammar.wickchoir import read
from research.token_grammar.cancelwall_h1 import source as candles
def alphabet(v):
    o,h,l,c=np.moveaxis(v,-1,0);d=np.maximum(h-l,1e-14)
    b=(c-o)/d;w=(np.minimum(o,c)-l-(h-np.maximum(o,c)))/d
    return tuple(a.reshape(-1,4,4).mean(2) for a in (b,w))
def choose(b,w,t):return np.where(t[:,None]>0,b,w)
def check():
    check_apply();check_arms()
    b=np.ones((2,4));w=-b
    d=np.array([.1,0]);np.testing.assert_equal(choose(b,w,d),np.r_[b[:1],w[1:]])
    q=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=q[[55]]
    f,a=candles(q,x,o-2*tr.H1);x[54,3]=8;y,b=candles(q,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();root=Path(".");date,release,net,cot_pins=source(root)
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);o=t-tr.DAY;v,s=candles(ht,hx,o-2*tr.H1)
    ix,z=arm(o,np.zeros(len(o)),date,release[1],net);ok=s&(ix>=0)
    b,w=alphabet(v);curr=z["cotmargin"][:,3];prev=z["old"][:,3]
    m=np.c_[z["clock"],curr>0]
    obs=dict(cross=np.c_[m,choose(b,w,curr)],lag=np.c_[m,choose(b,w,prev)],
             body=np.c_[m,b],wick=np.c_[m,w],both=np.c_[m,b,w])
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
      h1_sha256=tr.SOURCE,cot_evidence_sha256=cot_pins,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),cot_editions=int(np.unique(ix[adj]).size),
      context_disagreements=int(((curr[adj]>0)!=(prev[adj]>0)).sum()),
      decisions_vs_both=int(((pred["cross"]>p)!=(pred["both"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
