"""H1-584: conditional replay of BLS composition."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.creditstate_d1 import apply
from research.token_grammar.wickchoir import read,summary
PROTOCOL="54cae46c7c318bec7fd5c14268b1efc9d694f1e0"
BASE="bad6a20124a3d9bb5d150539a5d64c3213f8f7cf"
def design(o,r,when,month,deltas):
    i=np.searchsorted(when,o,"right")-1
    k=i.clip(0);j=(i-1).clip(0)
    age=(o-when[k])/tr.H1
    ok=(i>0)&(age>=0)&(age<96)&(month[k]-month[j]==1)
    z=deltas[k];old=deltas[j]
    size=abs(z).sum(1)
    current=np.prod(np.sign(z),axis=1)
    prior=np.prod(np.sign(old),axis=1)
    e=np.c_[age.clip(0,96)/96,r]
    m=np.c_[e,z.sum(1)/np.maximum(size,1),size/(size+100000)]
    return dict(cross=np.c_[m,current,current*r],stale=np.c_[m,prior,prior*r],margins=m,price=e),ok,i
def check():
    w=np.array([0,31,62])*tr.DAY
    d=np.array([[6,-2],[2,2],[8,1]])
    assert d[0].sum()==d[1].sum()
    x,g,i=design(np.array([31*tr.DAY-1,31*tr.DAY,35*tr.DAY]),np.ones(3),w,np.arange(3),d)
    np.testing.assert_equal(g,[False,True,False])
    assert x["cross"][1,-1]==1 and x["stale"][1,-1]==-1
    d[2]*=70
    y,v,j=design(np.array([31*tr.DAY-1,31*tr.DAY,35*tr.DAY]),np.ones(3),w,np.arange(3),d)
    for k in x: np.testing.assert_equal(x[k],y[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=Path("daily496/a");pr=(f/"private_editions.json").read_bytes();ev=(f/"metrics.json").read_bytes()
    source=json.loads(ev)
    assert source["protocol"]==BASE and not source["trained"]
    editions=json.loads(pr)
    assert len(editions)==source["counts"]["qualified"]==50
    assert [a["gate"] for a in editions]==[a["candidate_d1_gate"] for a in source["audit"] if "candidate_d1_gate" in a]
    dates=np.array([v["day"] for v in editions],dtype="datetime64[M]").astype(int)
    when=np.array([v["gate"][:10] for v in editions],dtype="datetime64[s]").astype(int)
    dl=np.array([v["deltas"] for v in editions]);assert (dl!=0).all()
    ht,hx=read("H1",folder,tr.H1);o=t-tr.H1
    u,has=tr.take(ht,hx[:,3],o-tr.H1,tr.H1,4)
    eff=u.sum(1)/np.maximum(abs(u).sum(1),1e-14)
    out.mkdir(parents=True,exist_ok=True)
    stats={}
    for lag in (2,5):
        obs,ok,ix=design(o,eff,when+(lag-2)*tr.DAY,dates,dl);ok&=has
        pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
        for d in np.unique(mo):
            start=int(d.astype("datetime64[s]").astype(int))
            train=ok&(t<start-20*tr.H1);hold=ok&(mo==d)
            if train.sum()<720 or len(np.unique(ix[train]))<12 or not hold.any():continue
            adj|=hold
            for k,x in obs.items():pred[k][hold]=apply(x,q,y,ix,train,hold)
        assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
        stats[str(lag)]=dict(coverage=int(ok.sum()),n=int(adj.sum()),editions=len(np.unique(ix[adj])),
            word_changed=int((obs["cross"][adj]!=obs["stale"][adj]).any(1).sum()),
            decision_changes_vs_stale=int(((pred["cross"]>p)!=(pred["stale"]>p)).sum()),
            pooled=summary(t,y,p,pred),support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
        np.savez_compressed(out/f"private_{lag}.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    out.joinpath("metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),source_audit_sha256=sha256(ev).hexdigest(),
      evidence_sha256=sha256(pr).hexdigest(),h1_sha256=tr.SOURCE,reference_sha256=ref,guards=stats),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
