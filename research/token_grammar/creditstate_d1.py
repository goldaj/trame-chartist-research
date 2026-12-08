"""Episode-weighted exploratory BTC correction from time-qualified SLOOS."""
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
P="dae9cadbaa9f33dff23979c18b0e2ac358f675a7"
PAIRS=((386,471),(387,472),(389,474),(391,476),(392,477))
def read(p,pins):
    a=Path(p).read_bytes();pins[p]=sha256(a).hexdigest();return json.loads(a)
def utc(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def archive():
    data=[];pins={}
    for d,h in PAIRS:
        daily=read(f"daily{d}/metrics.json",pins)
        clock=read(f"exotic{h}/metrics.json",pins)
        assert not daily["fit"] and not clock["fit"]
        assert set(daily["editions"])==set(clock["editions"])
        for k,r in daily["editions"].items():
            c=clock["editions"][k];release=c["printed_release_utc"][:10]
            dates=[release]+[r[x] for x in ("summary_last_update","table_last_update","last_update_on_both") if x in r]
            if k in ("201804","201904"):
                assert len(clock["april_all_respondent_counts"])==2 and all(
                    v["identical"] for v in clock["april_all_respondent_counts"].values())
                dates=[release]
            a,b=(r[x]["net_tightening_pct"]/100 for x in ("large_middle","small"))
            data.append((utc(max(dates))+tr.DAY,k,(a+b)/2,b-a))
    data.sort();assert len(data)==len({x[0] for x in data})==19
    return data,pins
def align(o,begin):
    ix=np.searchsorted(begin,o,side="right")-1
    age=(o-begin[np.maximum(ix,0)])//tr.DAY
    return ix,age,(ix>=1)&(age>=0)&(age<90)
def apply(x,q,y,ix,train,ev):
    _,g,n=np.unique(ix[train],return_inverse=True,return_counts=True)
    wt=1/n[g];wt/=sum(wt)
    a=x[train];mu=wt@a;a=a-mu
    c=np.linalg.solve((a.T*wt)@a+.1*np.eye(x.shape[1]),a.T@(wt*(y[train]-q[train])))
    return np.clip(q[ev]+.5*((x[ev]-mu)@c),0,1)
def evaluate(t,y,p,pred,group):
    groups,ix=np.unique(group,return_inverse=True)
    draws=np.random.default_rng(20261208).integers(len(groups),size=(2000,len(groups)))
    out={};boot={}
    for k,v in pred.items():
        tab=tr.confusion(y,v,p);blocks=np.stack([tab[ix==i].sum(0) for i in range(len(groups))])
        boot[k]=tr.ba(blocks[draws].sum(1))
        out[k]=dict(ba=float(tr.ba(tab.sum(0))),brier=float(np.mean((v-y)**2)),
                    changed_vs_reference=int(((v>p)!=(pred["base"]>p)).sum()))
    result={}
    for k in ("base","stale","age"):
        result[k]=dict(delta=out["cross"]["ba"]-out[k]["ba"],
          ci95=np.quantile(boot["cross"]-boot[k],[.025,.975]).tolist())
    return dict(blocks=len(groups),scores=out,paired_episode=result)
def check():
    g=np.array([0,5*tr.DAY,200*tr.DAY])
    ix,age,ok=align(np.array([-tr.DAY,4*tr.DAY,5*tr.DAY,94*tr.DAY,95*tr.DAY]),g)
    np.testing.assert_equal(ix,[-1,0,1,1,1]);np.testing.assert_equal(ok,[False,False,True,True,False])
    x=np.arange(4.)[:,None];p=np.full(4,.5);y=np.array([0.,1.,0.,1.])
    train=np.array([True,True,True,False]);ev=~train;x0=apply(x,p,y,np.arange(4),train,ev)
    y[-1]=0
    np.testing.assert_equal(x0,apply(x,p,y,np.arange(4),train,ev))
def run(out):
    check();data,pins=archive()
    rows,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(rows[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    begin=np.array([x[0] for x in data]);z=np.array([x[2:] for x in data])
    ix,age,ok=align(t-tr.DAY,begin)
    age=np.clip(age,0,90)[:,None]/90
    obs=dict(cross=np.c_[age,z[np.maximum(ix,0)]],stale=np.c_[age,z[np.maximum(ix-1,0)]],age=age)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or len(np.unique(ix[train]))<8 or not ev.any():continue
        adj|=ev
        for k,v in obs.items():pred[k][ev]=apply(v,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=pins,reference_sha256=ref,source_editions=len(data),eligible=int(ok.sum()),adjustable=int(adj.sum()),
      evaluation_editions=len(np.unique(ix[adj])),pooled=evaluate(t,y,p,pred,ix))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
