"""H1-664: reconstruct the SCE calendar and compare its slope against matched witnesses."""
from datetime import datetime,timedelta
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.jobflowfull_h1 import H
from research.token_grammar.expectationcurve_d1 import gate
from research.token_grammar.expectationready_d1 import ALL
PROTOCOL="c93181ced666c0143bac9c7f5305ee9a94ae8f19"
SPAN=72
UNIT=tr.H1
def macro():
    g=np.array([int((gate(d)[0]+timedelta(hours=1)).timestamp()) for _,d,*_ in ALL],dtype=np.int64)
    assert len(g)==36 and (np.diff(g)>SPAN*UNIT).all() and g.max()<tr.END
    p=np.asarray([[a,b] for _,_,a,b,*_ in ALL],float)/10
    return g,np.c_[p.mean(1),p[:,0]-p[:,1]]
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
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    r=np.c_[body.sum(1)/np.maximum(abs(body).sum(1),1e-14),np.sign(body[:,-1])]
    at,pp=macro();a,b,age,mask,idx=state(t-UNIT,at,pp);ok&=mask
    f=np.c_[r,age]
    obs=dict(cross=np.c_[f,a,r[:,0]*a[:,1]],stale=np.c_[f,b,r[:,0]*b[:,1]],
             additive=np.c_[f,a],clock=f,level=np.c_[f,a[:,0]],spread=np.c_[f,a[:,1]])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);counts=[];folds=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        raw=ok&(t<start-20*UNIT)
        complete=np.bincount(idx[raw],minlength=len(at)) == SPAN
        train=raw&complete[idx];ev=ok&(mo==month)
        if train.sum()<720 or complete.sum()<15 or not ev.any():continue
        adj|=ev;counts.append(int(complete.sum()));folds.append((train,ev))
    year=(t-UNIT).astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(np.unique(year[adj]))>=2 and adj.sum()==1440 and len(np.unique(idx[adj]))==20, "coverage veto, no fit"
    for train,ev in folds:
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def change(k):return (pred["cross"]>p)!=(pred[k]>p)
    def subset(f):return summary(t[f],y[f],p[f],{k:v[f] for k,v in pred.items()})
    results=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      uncertainty_used=False,reserve_opened=False,h1_sha256=tr.SOURCE,reference_sha256=ref,
      source_series_sha256=sha256(at.tobytes()+pp.tobytes()).hexdigest(),
      eligible_editions=len(np.unique(idx[ok])),adjusted_editions=len(np.unique(idx[adj])),min_train_editions=min(counts),
      changed_vs_additive=int(change("additive").sum()),changed_vs_stale=int(change("stale").sum()),
      decisions={k:dict(repairs=int((change(k)&((pred["cross"]>p)==y.astype(bool))).sum()),degrades=int((change(k)&((pred["cross"]>p)!=y.astype(bool))).sum())) for k in ("base","additive","stale","clock","level","spread")},
      pooled=subset(np.ones(len(t),bool)),matched=subset(adj),
      per_year={str(j):dict(support=int((adj&(year==j)).sum()),editions=len(np.unique(idx[adj&(year==j)])),
        scores=subset(adj&(year==j))["scores"]) for j in np.unique(year[adj])})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(results,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,edition=idx,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
