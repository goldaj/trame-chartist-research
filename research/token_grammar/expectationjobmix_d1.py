"""D1-582: macro fusion anchored to JOLTS with older, causally available SCE."""
from datetime import datetime,timedelta
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.jobflowfull_h1 import D,DATA,gate,utc
from research.token_grammar.jobflowresolution_h1 import LEVELS
from research.token_grammar.expectationpilot_d1 import macro as sce
PROTOCOL="1b79a02899039c8f625a52ca26402f89ea9b12f3"
SPAN=6
UNIT=tr.DAY
def macro():
    g=np.array([int(gate(utc(d,10,0),D).timestamp()) for d,*_ in DATA],dtype=np.int64)
    assert len(g)==36 and (np.diff(g)>SPAN*UNIT).all() and g.max()<tr.END
    return g,np.log(np.asarray([x[0][2]/x[1][2] for x in LEVELS],float))
def other(o,g,q):
    j=np.searchsorted(g,o,side="left")-1;k=np.maximum(j,0);prev=np.maximum(k-1,0)
    age=(o-g[k])/tr.DAY
    return q[k],q[prev],age/45,(j>0)&(age<=45),k
def state(o,g,p):
    j=np.searchsorted(g,o,side="left")-1
    k=np.maximum(j,0);prev=np.maximum(k-1,0)
    age=(o-g[k])/UNIT
    ok=(j>0)&(age<=SPAN)
    return p[k],p[prev],age/SPAN,ok,k
def check():
    g=np.array([0,100,200])*UNIT;p=np.arange(12.).reshape(3,4)
    t=np.array([100,101,106,107,199])*UNIT
    a=state(t,g,p);assert a[3].tolist()==[False,True,True,False,False]
    p[-1]*=8
    for v,w in zip(a,state(t,g,p)):np.testing.assert_equal(v,w)
    g=np.array([0,31,62])*tr.DAY;p=np.arange(6.).reshape(3,2)
    t=np.array([31,32,62,63])*tr.DAY
    a=other(t,g,p);assert a[4].tolist()==[0,1,1,2]
    p[-1]*=8
    for v,w in zip([x[:-1] for x in a],other(t,g,p)):np.testing.assert_equal(v,w[:-1])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    r=np.c_[body.sum(1)/np.maximum(abs(body).sum(1),1e-14),np.sign(body[:,-1])]
    at,pp=macro();a,b,age,mask,idx=state(t-UNIT,at,pp)
    st,sp=sce();c,d,secondage,otherok,sceidx=other(t-UNIT,st,sp)
    ok&=mask&otherok
    switches=sum(len(np.unique(sceidx[ok&(idx==j)]))>1 for j in np.unique(idx[ok]))
    assert switches==5
    f=np.c_[r,age,secondage]
    obs=dict(cross=np.c_[f,a,c,a*c[:,1]],stale=np.c_[f,a,d,a*d[:,1]],
             additive=np.c_[f,a,c],clock=f,jolts=np.c_[f,a],sce=np.c_[f,c])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);counts=[];folds=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        raw=ok&(t<start-20*UNIT)
        complete=np.bincount(idx[raw],minlength=len(at)) == SPAN
        train=raw&complete[idx];ev=ok&(mo==month)
        if train.sum()<90 or complete.sum()<15 or not ev.any():continue
        adj|=ev;counts.append(int(complete.sum()));folds.append((train,ev))
    year=(t-UNIT).astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(np.unique(year[adj]))>=2 and adj.sum()==114 and len(np.unique(idx[adj]))==19, "coverage veto, no fit"
    for train,ev in folds:
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def change(k):return (pred["cross"]>p)!=(pred[k]>p)
    def subset(f):return summary(t[f],y[f],p[f],{k:v[f] for k,v in pred.items()})
    results=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      uncertainty_used=False,second_release_switches=int(switches),reserve_opened=False,h1_sha256=tr.SOURCE,reference_sha256=ref,
      source_series_sha256=sha256(at.tobytes()+pp.tobytes()+st.tobytes()+sp.tobytes()).hexdigest(),
      eligible_editions=len(np.unique(idx[ok])),adjusted_editions=len(np.unique(idx[adj])),min_train_editions=min(counts),
      changed_vs_additive=int(change("additive").sum()),changed_vs_stale=int(change("stale").sum()),
      decisions={k:dict(repairs=int((change(k)&((pred["cross"]>p)==y.astype(bool))).sum()),degrades=int((change(k)&((pred["cross"]>p)!=y.astype(bool))).sum())) for k in ("base","additive","stale","clock","jolts","sce")},
      pooled=subset(np.ones(len(t),bool)),matched=subset(adj),
      per_year={str(j):dict(support=int((adj&(year==j)).sum()),editions=len(np.unique(idx[adj&(year==j)])),
        scores=subset(adj&(year==j))["scores"]) for j in np.unique(year[adj])})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(results,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,edition=idx,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
