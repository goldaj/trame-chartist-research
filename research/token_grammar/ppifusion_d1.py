"""D1-538: first as-of fusion of PPI and G.17 on established daily cohort."""
from datetime import datetime,timedelta
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar import ppisupport_d1 as cal
from research.token_grammar import ppirebound19_h1 as c19
PROTOCOL="5671d2a35f366849f139a1ad6f1a215397916735"
DAY=timedelta(days=1)
def macro():
    b=cal.c
    pre=c19.EARLY+c19.LATE
    a=b.early.PPI+b.LATE
    z=[]
    for s,month,x,*_ in cal.first21+cal.LATE:
        d=datetime.strptime(s,"%Y%m%d")
        z.append((d.strftime("%m%d%Y"),d.replace(hour=8,tzinfo=b.clock.ET).tzname(),month,x))
    pp=pre+a+z;ind=c19.G17+b.G17+cal.out21+cal.lastout21
    v=b.collect(pp,ind);assert len(v)==36
    g=np.array([max(int((datetime.fromisoformat(x[k])+timedelta(hours=1)).timestamp())//tr.DAY+1
        for k in ("ppi_utc","g17_utc"))*tr.DAY for x in v],dtype=np.int64)
    assert (np.diff(g)>6*tr.DAY).all() and g.max()<tr.END
    return g,np.array([x[-1] for x in pp]),np.array([x[3] for x in ind])
def state(o,g,p,u):
    j=np.searchsorted(g,o,side="right")-1
    k=np.maximum(j,0);prev=np.maximum(k-1,0)
    ok=(j>0)&(o-g[k]<6*tr.DAY)
    return p[k],p[prev],u[k],ok,k
def seq(a):
    s=np.c_[a[:,0],a[:,1:]-a[:,:1]]
    return s/(1+abs(s))
def arms(r,p,g):
    v=p[:,0]*g[:,0]
    return np.c_[r,p,g,v,v*r[:,0],np.ptp(p[:,1:],axis=1)*np.ptp(g[:,1:],axis=1)]
def check():
    g=np.array([0,31,62])*tr.DAY;p=np.arange(12.).reshape(3,4);u=p+5
    t=np.array([30,31,36,37,61])*tr.DAY
    a=state(t,g,p,u);assert a[3].tolist()==[False,True,True,False,False]
    p[-1]*=8;u[-1]*=7
    for v,w in zip(a,state(t,g,p,u)):np.testing.assert_equal(v,w)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    r=np.c_[body.sum(1)/np.maximum(abs(body).sum(1),1e-14),np.sign(body[:,-1])]
    at,pp,gg=macro();a,b,c,mask,idx=state(t-tr.DAY,at,pp,gg);ok&=mask
    sa,sb,sc=map(seq,(a,b,c))
    obs=dict(cross=arms(r,sa,sc),stale=arms(r,sb,sc),additive=np.c_[r,sa,sc],price=r,macro=np.c_[sa,sc])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);counts=[];folds=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        raw=ok&(t<start-20*tr.DAY)
        complete=np.bincount(idx[raw],minlength=len(at))==6
        train=raw&complete[idx];ev=ok&(mo==month)
        if train.sum()<90 or complete.sum()<15 or not ev.any():continue
        adj|=ev;counts.append(int(complete.sum()));folds.append((train,ev))
    year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(np.unique(year[adj]))>=2
    for train,ev in folds:
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def change(k):return (pred["cross"]>p)!=(pred[k]>p)
    def subset(f):return summary(t[f],y[f],p[f],{k:v[f] for k,v in pred.items()})
    results=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,
      source_series_sha256=sha256(at.tobytes()+pp.tobytes()+gg.tobytes()).hexdigest(),
      eligible_editions=len(np.unique(idx[ok])),adjusted_editions=len(np.unique(idx[adj])),min_train_editions=min(counts),
      adjusted_edition_signs={str(k):int((np.sign(pp[:,0]*gg[:,0])[np.unique(idx[adj])]==k).sum()) for k in (-1,0,1)},
      changed_vs_additive=int(change("additive").sum()),changed_vs_stale=int(change("stale").sum()),
      pooled=subset(np.ones(len(t),bool)),matched=subset(adj),
      per_year={str(j):dict(support=int((adj&(year==j)).sum()),editions=len(np.unique(idx[adj&(year==j)])),
        scores=subset(adj&(year==j))["scores"]) for j in np.unique(year[adj])})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(results,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,edition=idx,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
