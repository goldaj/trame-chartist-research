"""H1-628: first-print PPI while current G.17 remains unavailable."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar import ppiwaitmask_d1 as cal
PROTOCOL="27ce5d5d79735ff40dc12c0f9575337f3b718cd7"
def state(o,pg,gg,full,pv,gv):
    ix=np.searchsorted(pg,o,side="right")-1
    j=np.maximum(ix,0);prev=np.maximum(j-1,0)
    k=np.searchsorted(full,o,side="right")-1
    z=np.maximum(k,0)
    mask=(ix>0)&(k>=0)&(o<gg[j])
    age=np.maximum(0,(o-pg[j])/tr.H1);oldage=np.maximum(0,(o-full[z])/tr.H1)
    return mask,j,pv[j],pv[prev],gv[z],age/(24+age),oldage/(24+oldage)
def check():
    o=np.array([9,11,15,16,19])*tr.H1
    p=np.array([3,10,20])*tr.H1;g=np.array([4,18,22])*tr.H1
    v=np.array([.2,.3,.4]);b=np.array([.6,.7,.8])
    a=state(o,p,g,g,v,b);assert a[0].tolist()==[False,True,True,True,False]
    c=state(o[:4],p,g+np.array([0,5,0])*tr.H1,g+np.array([0,5,0])*tr.H1,v,np.array([.6,9.,.8]))
    for x,z in zip(a,c):np.testing.assert_equal(x[:4],z)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,valid=source(ht,hx,t-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    r=np.c_[body.sum(1)/np.maximum(abs(body).sum(1),1e-14),np.sign(body[:,-1])]
    src=cal.dates();clock=cal.cal.c.clock
    stamps=lambda key:[datetime.fromisoformat(z[key]) for z in src]
    p_at=stamps("ppi_utc");g_at=stamps("g17_utc")
    old=[clock.utc(clock.date(a),9,15) for a,*_ in cal.c18.DATA]
    norm=lambda z: z/(1+abs(z))
    pv=norm(np.array([z["ppi"]["total"] for z in src]))
    gv=norm(np.array([z[3][0] for z in cal.c18.DATA]+[z["g17_total"] for z in src]))
    cohorts={};private=dict(t=t,y=y,prior=p)
    for extra in (1,2):
        def time(v):return (np.array([int(z.timestamp()) for z in v])//tr.H1+extra+1)*tr.H1
        pg,gg,full=map(time,(p_at,g_at,old+g_at))
        mask,ix,a,b,g,age,age0=state(t-tr.H1,pg,gg,full,pv,gv)
        support=mask&valid
        expected=np.maximum(0,(gg-pg)//tr.H1)
        m=np.c_[r,g,age,age0]
        def phrase(v):return np.c_[m,v,v*g,v*r[:,0]]
        obs=dict(cross=phrase(a),stale=phrase(b),clock=m)
        pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);fold=[];ns=[]
        for month in np.unique(mo):
            start=int(month.astype("datetime64[s]").astype(int))
            raw=support&(t<start-20*tr.H1)
            complete=(np.bincount(ix[raw],minlength=len(pg))==expected)&(expected>0)
            tt=raw&complete[ix];ev=support&(mo==month)
            if tt.sum()<720 or complete.sum()<15 or not ev.any():continue
            adj|=ev;fold.append((tt,ev));ns.append(int(complete.sum()))
        yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
        assert len(np.unique(yr[adj]))>=2
        for tt,ev in fold:
            for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,tt,ev)
        assert all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
        def subset(f):return summary(t[f],y[f],p[f],{k:v[f] for k,v in pred.items()})
        def d(k):
            a=(pred["cross"]>p)==y;z=(pred[k]>p)==y
            return dict(repair=int((a&~z).sum()),harm=int((~a&z).sum()),
            positive_editions=sum(int((a&(ix==j)&adj).sum())>int((z&(ix==j)&adj).sum()) for j in np.unique(ix[adj])),
            negative_editions=sum(int((a&(ix==j)&adj).sum())<int((z&(ix==j)&adj).sum()) for j in np.unique(ix[adj])))
        cohorts[str(extra)]=dict(eligible=int(support.sum()),editions=len(np.unique(ix[adj])),
            min_train_editions=min(ns),n=int(adj.sum()),by_year={str(j):int((adj&(yr==j)).sum()) for j in np.unique(yr[adj])},
            pooled=subset(np.ones(len(t),bool)),matched=subset(adj),changes={k:d(k) for k in ("base","stale","clock")})
        private.update({str(extra)+"_"+k:v for k,v in dict(adjustable=adj,edition=ix,**pred).items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,
      no_reserve=True,matched_on_first_print=True,cohorts=cohorts)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**private)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
