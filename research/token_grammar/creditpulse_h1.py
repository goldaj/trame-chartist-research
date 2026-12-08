"""Exploratory 48-hour post-release credit pulse with stale-delta control."""
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.creditstate_d1 import read,PAIRS,apply,evaluate
P="f9b39415b56c045b43fbee38089dbcf45a44dd13"
def catalog():
    data=[];pins={}
    for d,h in PAIRS:
        daily=read(f"daily{d}/metrics.json",pins)
        clock=read(f"exotic{h}/metrics.json",pins)
        assert not daily["fit"] and not clock["fit"]
        assert set(daily["editions"])==set(clock["editions"])
        for k,r in daily["editions"].items():
            if k=="202107":continue
            c=clock["editions"][k];release=c["printed_release_utc"][:10]
            dates=[r[x] for x in ("summary_last_update","table_last_update","last_update_on_both") if x in r]
            if k in ("201804","201904"):
                assert len(clock["april_all_respondent_counts"])==2 and all(
                    v["identical"] for v in clock["april_all_respondent_counts"].values())
            else:assert set(dates)=={release}
            gate=int(datetime.fromisoformat(c["conservative_first_full_hour_utc"]).timestamp())
            a,b=(r[x]["net_tightening_pct"]/100 for x in ("large_middle","small"))
            data.append((gate,k,(a+b)/2,b-a))
    data.sort();assert len(data)==len({x[0] for x in data})==18
    return data,pins
def align(o,begin):
    ix=np.searchsorted(begin,o,side="right")-1
    age=(o-begin[np.maximum(ix,0)])//tr.H1
    return ix,age,(ix>=2)&(age>=0)&(age<48)
def check():
    begin=np.array([0,72,144])*tr.H1
    ix,age,ok=align(np.array([143,144,191,192])*tr.H1,begin)
    np.testing.assert_equal(ix,[1,2,2,2]);np.testing.assert_equal(ok,[False,True,True,False])
def run(out):
    check();data,pins=catalog()
    rows,ref=tr.hourly(Path("."),54);t,y,p,q=(rows[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    begin=np.array([x[0] for x in data]);z=np.array([x[2:] for x in data])
    delta=np.diff(z,axis=0,prepend=z[:1])
    ix,age,ok=align(t-tr.H1,begin)
    age=np.clip(age,0,48)[:,None]/48
    obs=dict(cross=np.c_[age,delta[np.maximum(ix,0)]],stale=np.c_[age,delta[np.maximum(ix-1,0)]],age=age)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<360 or len(np.unique(ix[train]))<8 or not ev.any():continue
        adj|=ev
        for k,v in obs.items():pred[k][ev]=apply(v,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=pins,reference_sha256=ref,source_editions=len(data),eligible=int(ok.sum()),adjustable=int(adj.sum()),
      evaluation_editions=len(np.unique(ix[adj])),pooled=evaluate(t,y,p,pred,ix),
      active={k:dict(ba=float(tr.ba(tr.confusion(y[adj],v[adj],p[adj]).sum(0))),
                     brier=float(np.mean((v[adj]-y[adj])**2))) for k,v in pred.items()})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
