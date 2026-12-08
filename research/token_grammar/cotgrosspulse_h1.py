"""D1-457: futures positioning chooses the textual surface."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.creditstate_d1 import apply,check as check_apply
from research.s3r_exotic.cotmargin_h1_272 import source,arm,check_arms
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.s3r_exotic.cotmargin_h1_272 import parse
from research.token_grammar.cotgrossclause_d1 import ratios,check as cot_check
PROTOCOL="a32d70ac58e692d2af48c9e0010d478a14054949"
def efficiency(v):
    return v.sum(1)/np.maximum(abs(v).sum(1),1e-14)
def glyph(e,f,state):
    return np.c_[state*e,state*(e-f)]
def check():
    cot_check()
    e=np.full(2,.5);f=-e
    np.testing.assert_equal(glyph(e,f,np.array([-1,1])),[[-.5,-1],[.5,1]])
    ts=np.arange(80)*tr.H1;q=np.exp(np.arange(80)/1000);o=ts[[55]]
    x,a=tr.take(ts,q,o-tr.H1,tr.H1,8);q[55:]*=9;y,b=tr.take(ts,q,o-tr.H1,tr.H1,8)
    assert a.all() and b.all();np.testing.assert_equal(x,y)
def run(out):
    check();root=Path(".");date,release,net,cot_pins=source(root)
    dt,ref=tr.hourly(root,54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    raw=(root/"cot_sources/cme_133741_pre2022.json").read_bytes()
    tape=parse(raw)
    x=np.array([(l/n,s/n) for n,l,s in tape.values()])
    np.testing.assert_allclose(x[:,0]-x[:,1],net,atol=1e-14)
    ht,hx=read("H1",f,tr.H1);g,valid=tr.take(ht,hx[:,3],t-2*tr.H1,tr.H1,8)
    ix,z=arm(t-tr.H1,np.zeros(len(t)),date,release[1],net);ok=(ix>=0)&valid
    k=np.maximum(ix,2)
    d=x[k]-x[k-1];old=x[k-1]-x[k-2]
    u,v=ratios(d)[:,0],ratios(old)[:,0]
    e0=efficiency(g[:,-4:]);e1=efficiency(g)
    m=np.c_[z["clock"],net[k],net[k]-net[k-1],d.sum(1),u,e0,e1]
    obs=dict(cross=np.c_[m,glyph(e0,e1,u)],lag=np.c_[m,glyph(e0,e1,v)],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or np.unique(ix[train]).size<12 or not ev.any(): continue
        adj|=ev
        for kn,features in obs.items(): pred[kn][ev]=apply(features,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,cot_evidence_sha256=cot_pins,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),cot_editions=int(np.unique(ix[adj]).size),
      differing_word_vs_lag=int((u[adj]!=v[adj]).sum()),
      decisions_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred),support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
