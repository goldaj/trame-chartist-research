"""D1-499: conditional replay of two revisions of the same reference month."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.creditstate_d1 import apply
from research.token_grammar.wickchoir import summary
P="53dae6e3ac44e75151649f4de1e43e8b26c95b2a"
BASE="bad6a20124a3d9bb5d150539a5d64c3213f8f7cf"
BRIDGE="0e13f3a69b937ddc1b5c1fc38b0a7d97f7c8dcc7"
def word(a,b):
    return np.c_[np.sign(a)*np.sign(b),1-abs(a+b)/np.maximum(abs(a)+abs(b),1)]
def design(o,g,m,d):
    k=np.searchsorted(g,o,"right")-1
    j=k.clip(0);v=(k-1).clip(0)
    age=(o-g[j])/tr.DAY
    ok=(k>0)&(age>=0)&(age<6)&(m[j]-m[v]==1)
    a,b,c=d[v,1],d[j,0],d[v,0]
    day=age.clip(0,6)[:,None]/6
    m=np.c_[day,a/(abs(a)+100000),b/(abs(b)+100000)]
    return dict(cross=np.c_[m,word(a,b)],stale=np.c_[m,word(c,b)],margins=m,age=day),ok,k
def check():
    np.testing.assert_equal(word(np.array([1,1]),np.array([-1,1])),[[-1,1],[1,0]])
    g=np.array([0,31,62])*tr.DAY
    d=np.array([[-1,2],[-2,1],[5,7]])
    o=np.array([31*tr.DAY-1,31*tr.DAY,37*tr.DAY])
    a,ok,k=design(o,g,np.arange(3),d);np.testing.assert_equal(ok,[False,True,False])
    d[-1]*=99
    b,v,j=design(o,g,np.arange(3),d)
    for n in a:np.testing.assert_equal(a[n],b[n])
def run(out):
    check();f=Path("daily496/a");pr=(f/"private_editions.json").read_bytes();ev=(f/"metrics.json").read_bytes()
    b=Path("daily497/metrics.json").read_bytes();bridge=json.loads(b);assert bridge["protocol"]==BRIDGE
    assert bridge["prior_audit_sha256"]==sha256(ev).hexdigest()
    assert bridge["counts"]["revision_chain"]["False"]==0
    source=json.loads(ev);assert source["protocol"]==BASE and not source["trained"]
    editions=json.loads(pr);assert len(editions)==source["counts"]["qualified"]==50
    assert [a["gate"] for a in editions]==[a["candidate_d1_gate"] for a in source["audit"] if "candidate_d1_gate" in a]
    dates=np.array([v["day"] for v in editions],dtype="datetime64[M]").astype(int)
    when=np.array([v["gate"][:10] for v in editions],dtype="datetime64[s]").astype(int)
    dl=np.array([v["deltas"] for v in editions]);assert (dl!=0).all()
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    out.mkdir(parents=True,exist_ok=True)
    stats={}
    for lag in (2,5):
        obs,ok,ix=design(t-tr.DAY,when+(lag-2)*tr.DAY,dates,dl)
        pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
        for d in np.unique(mo):
            start=int(d.astype("datetime64[s]").astype(int))
            train=ok&(t<start-20*tr.DAY);hold=ok&(mo==d)
            if train.sum()<90 or len(np.unique(ix[train]))<15 or not hold.any():continue
            adj|=hold
            for k,x in obs.items():pred[k][hold]=apply(x,q,y,ix,train,hold)
        assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
        stats[str(lag)]=dict(coverage=int(ok.sum()),n=int(adj.sum()),editions=len(np.unique(ix[adj])),
            word_changed=int((obs["cross"][adj]!=obs["stale"][adj]).any(1).sum()),
            decision_changes_vs_stale=int(((pred["cross"]>p)!=(pred["stale"]>p)).sum()),
            pooled=summary(t,y,p,pred),support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
        np.savez_compressed(out/f"private_{lag}.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    out.joinpath("metrics.json").write_text(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=sha256(pr).hexdigest(),bridge_sha256=sha256(b).hexdigest(),reference_sha256=ref,guards=stats),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
