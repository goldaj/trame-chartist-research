"""D1-659: interaction of relative ETH rotation and stablecoin dislocation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.s3r_exotic.pegstress_h1_238 import source as peg_source, PIN
PROTOCOL="7fa84f70f30c108fc58a3ba92bbf9baa1c345bc6"
def gather(t,x,o,n):
    wanted=o[:,None]-np.arange(n-1,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)
def change(a):
    return np.sign(np.round(np.diff(a,axis=1),12))
def parts(x):
    return x.reshape(-1,4,4).mean(2)
def fields(e,g):
    z=np.zeros((len(e),1));old=g[:,:-1]
    gp=np.c_[z,old]
    alt=np.c_[z,old[:,np.r_[np.arange(0,15,2),np.arange(1,15,2)]]]
    now=np.c_[z,-g[:,1:]]
    m=np.c_[parts(e),parts(abs(e)),parts(g),parts(abs(g))]
    def mix(x):return np.c_[m,parts(e*x),parts(e*abs(x))]
    return dict(cross=mix(gp),permute=mix(alt),simultaneous=mix(now),margins=m)
def check():
    a=np.zeros((1,16));b=a.copy();a[0,2]=1;b[0,1]=1
    r=fields(a,b)
    assert r["cross"][0,16]==.25 and r["permute"][0,16]==0 and r["simultaneous"][0,16]==0
    t=np.arange(100)*tr.H1;v=np.arange(100);o=t[[90]]
    a,ok=gather(t,v,o-2*tr.H1,17);v[89:]*=30
    b,g=gather(t,v,o-2*tr.H1,17)
    assert a[0,-1]==88 and ok.all() and g.all();np.testing.assert_equal(a,b)
    k=np.arange(100)!=85;assert not gather(t[k],v[k],o-2*tr.H1,17)[1].any()
def run(out):
    check();folder=Path("input");root=Path(".")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    tape={};pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    assert sorted(pins)==MONTHS
    for m in MONTHS:
        info,v=load_month(root/"ethphase_sources",m,False)
        assert info["sha256"]==pins[m] and not tape.keys()&v.keys()
        tape.update(v)
    et=np.array(sorted(tape));ep=np.array([tape[k] for k in et])
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    o=t-tr.DAY-2*tr.H1
    pg=peg_source(root);pt=np.array(sorted(pg));pp=np.array([pg[k] for k in pt])
    e,ek=gather(et,ep,o,17);pval,pk=gather(pt,pp,o,17);ok=ek&pk
    e=change(np.log(np.where(ok[:,None],e,1.)))
    g=change(abs(np.log(np.where(ok[:,None],pval,1.))))
    obs=fields(e,g)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,features in obs.items(): pred[kn][ev]=tr.fit(features,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,eth_evidence_sha256=pins,peg_manifest_sha256=PIN,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),
      rows_interactions_changed={k:int(np.any(v[adj,16:]!=obs["cross"][adj,16:],axis=1).sum()) for k,v in obs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

