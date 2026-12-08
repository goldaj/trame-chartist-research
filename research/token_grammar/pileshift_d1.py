"""Transfer a typed stack decoder from amplitude to volume letters."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typepile_h1 import pack,check as check_parser
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="da9f91cedcf5d20a2806211489d34bedc545f448"
SEED=20261208

def surfaces(r,v):
    s=np.sign(r).astype(int);ta=(abs(r)>1).astype(int);tb=(v>1).astype(int)
    return s,ta,tb

def transfer(a,b,q,y,train,ev):
    assert not (train&ev).any()
    f=b.copy()
    f[train]=a[train]
    return tr.fit(f,q,y,train,ev)

def check():
    check_source();check_parser()
    r=np.array([[.5,2,-2,-.5]])
    v=np.array([[.5,2,.5,2]])
    s,a,b=surfaces(r,v)
    assert pack(s,a,"stack")[0,0]==0 and pack(s,b,"stack")[0,0]==1
    x=np.arange(20)[:,None]/20;z=x/2;q=np.full(20,.5);y=x[:,0]>.4
    trn=np.arange(20)<10;ev=np.arange(20)>=15
    p=transfer(x,z,q,y,trn,ev)
    y[ev]=~y[ev];z[trn]=9
    np.testing.assert_equal(transfer(x,z,q,y,trn,ev),p)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    s,ta,tb=surfaces(r,v)
    i=np.r_[np.random.default_rng(SEED).permutation(15),15]
    pa,pb,pp=(pack(s,z,"stack") for z in (ta,tb,tb[:,i]))
    m=np.c_[s.mean(1),s[:,-1],ta.mean(1),tb.mean(1)]
    a,b,w=(np.c_[m,z] for z in (pa,pb,pp))
    obs=dict(volume=b,amplitude=a,permuted=w,margins=m)
    pred={k:q.copy() for k in ("base","cross",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,r_ in obs.items(): pred[k][ev]=tr.fit(r_,q,y,train,ev)
        pred["cross"][ev]=transfer(a,b,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    prev=(q>p)==y
    changes={}
    for k,v_ in pred.items():
        new=(v_>p)==y
        changes[k]=dict(repairs=int((~prev&new).sum()),harms=int((prev&~new).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      type_agreement=float((ta[adj]==tb[adj]).mean()),
      mean_open={k:float(v[adj,0].mean()*16) for k,v in (("amplitude",pa),("volume",pb),("permuted",pp))},
      changes=changes,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
