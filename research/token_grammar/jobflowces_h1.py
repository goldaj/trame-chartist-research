"""H1-656: combine the first JOLTS count ratio and the latest verified first CES print."""
from datetime import datetime,timedelta
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.jobflowfull_h1 import DATA, gate, utc, H
from research.token_grammar.jobflowresolution_h1 import LEVELS
from research.token_grammar.cesrestoredsupport_h1 import SOURCES,releases
from research.s3r_exotic.workprint_source import parse
PROTOCOL="6c6c0119f616cc8a05a61ecb231e05ac643eb49d"
SPAN=72
UNIT=tr.H1
def macro():
    g=np.array([int(gate(utc(d,10,0),H).timestamp()) for d,*_ in DATA],dtype=np.int64)
    assert len(g)==36 and (np.diff(g)>SPAN*UNIT).all() and g.max()<tr.END
    return g,np.log(np.asarray([x[4] for x in DATA],float))
def state(o,g,p):
    j=np.searchsorted(g,o,side="left")-1
    k=np.maximum(j,0);prev=np.maximum(k-1,0)
    age=(o-g[k])/UNIT
    ok=(j>0)&(age<=SPAN)
    return p[k],p[prev],age/SPAN,ok,k
def check():
    g=np.array([0,100,200])*UNIT;p=np.arange(12.).reshape(3,4)
    t=np.array([100,101,172,173,199])*UNIT
    a=state(t,g,p);assert a[3].tolist()==[False,True,True,False,False]
    p[-1]*=8
    for v,w in zip(a,state(t,g,p)):np.testing.assert_equal(v,w)
def payroll(period):
    override={d:(h,k,b,a,clock) for s in SOURCES for d,h,k,b,a,clock in s["rows"]}
    tm=[];values=[];hashes=[]
    for u,good,_ in releases():
        d=u.date().isoformat()
        raw=(Path("workprint_sources")/f"empsit_{u:%m%d%Y}.htm.prefix").read_bytes()
        digest=sha256(raw).hexdigest()
        if d in override:
            h,k,b,a,clock=override[d]
            assert not good and h==digest and a-b==k and u.isoformat()==clock
        elif good:
            p,e=parse(raw,d);assert e is None
            k=p["payroll"]/1000
        else:k=float("nan")
        if d=="2020-05-08":assert np.isnan(k) and d not in override
        tm.append(int(gate(u,period).timestamp()));values.append(np.arcsinh(k/100))
        hashes.append([d,digest])
    return np.array(tm),np.array(values),hashes
def join(o,t,v):
    idx=np.searchsorted(t,o,side="right")-1
    return np.where(idx>=0,v[np.maximum(0,idx)],np.nan),idx
def jointcheck():
    t=np.array([5,12,25]);o=np.array([3,5,11,12,19]);v=np.array([2.,np.nan,9.])
    a,idx=join(o,t,v)
    np.testing.assert_equal(a,np.array([np.nan,2.,2.,np.nan,np.nan]))
    v[-1]=123
    np.testing.assert_equal(a,join(o,t,v)[0])
    assert idx[3]==1
def run(out):
    check();jointcheck();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    r=np.c_[body.sum(1)/np.maximum(abs(body).sum(1),1e-14),np.sign(body[:,-1])]
    at,pp=macro();np.testing.assert_equal(len(at),len(LEVELS))
    ratios=np.log(np.asarray([x[0][2]/x[1][2] for x in LEVELS],float))
    a,b,age,mask,idx=state(t-UNIT,at,ratios)
    ct,cp,hashes=payroll(H)
    c,cesidx=join(t-UNIT,ct,cp)
    ok&=mask&np.isfinite(c)
    rr=pp[idx,2]-pp[idx,3]
    f=np.c_[r,age];g=np.c_[f,c]
    obs=dict(cross=np.c_[g,a,c*a],stale=np.c_[g,b,c*b],additive=np.c_[g,a],
             ces=g,ratio=np.c_[f,a],clock=f,rounded=np.c_[g,rr,c*rr])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);counts=[];folds=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        raw=ok&(t<start-20*UNIT)
        complete=np.bincount(idx[raw],minlength=len(at)) == SPAN
        train=raw&complete[idx];ev=ok&(mo==month)
        if train.sum()<720 or complete.sum()<15 or not ev.any():continue
        adj|=ev;counts.append(int(complete.sum()));folds.append((train,ev))
    year=(t-UNIT).astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(np.unique(year[adj]))>=2 and adj.sum()==1368 and len(np.unique(idx[adj]))==19, "coverage veto, no fit"
    for train,ev in folds:
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def change(k):return (pred["cross"]>p)!=(pred[k]>p)
    def subset(f):return summary(t[f],y[f],p[f],{k:v[f] for k,v in pred.items()})
    results=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      latest_ces=True,ces_prefix_hashes=hashes,reserve_opened=False,h1_sha256=tr.SOURCE,reference_sha256=ref,
      source_series_sha256=sha256(at.tobytes()+pp.tobytes()+ratios.tobytes()+ct.tobytes()+cp.tobytes()).hexdigest(),
      eligible_editions=len(np.unique(idx[ok])),adjusted_editions=len(np.unique(idx[adj])),min_train_editions=min(counts),
      changed_vs_additive=int(change("additive").sum()),changed_vs_stale=int(change("stale").sum()),
      decisions={k:dict(repairs=int((change(k)&((pred["cross"]>p)==y.astype(bool))).sum()),degrades=int((change(k)&((pred["cross"]>p)!=y.astype(bool))).sum())) for k in ("base","additive","stale","clock","ces","ratio","rounded")},
      pooled=subset(np.ones(len(t),bool)),matched=subset(adj),
      per_year={str(j):dict(support=int((adj&(year==j)).sum()),editions=len(np.unique(idx[adj&(year==j)])),
        scores=subset(adj&(year==j))["scores"]) for j in np.unique(year[adj])})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(results,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,edition=idx,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
