"""Daily pilot on the research-only G.17 archive, no revised fields."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.industrypulse_h1 import releases,state,compose,check as shared_check
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="6f0d045cee1c440afc77ddea1914f8be5dd319f5"
def check():
    shared_check()
    g=np.array([0,31,62])*tr.DAY;v=np.arange(12.).reshape(3,4)
    t=np.array([30,31,36,37,61])*tr.DAY
    a,b,k,j=state(t,g,v,tr.DAY,6); assert k.tolist()==[False,True,True,False,False]
    v[-1]*=7;np.testing.assert_equal((a,b,k,j),state(t,g,v,tr.DAY,6))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    r=np.c_[body.sum(1)/np.maximum(abs(body).sum(1),1e-14),np.sign(body[:,-1])]
    at,values,src=releases();g=((at+tr.H1)//tr.DAY+1)*tr.DAY
    v,w,release,edition=state(t-tr.DAY,g,values,tr.DAY,6);ok&=release
    hd,ad,f=compose(r,v);_,_,z=compose(r,w)
    obs=dict(cross=f,stale=z,additive=ad,headline=hd,price=r)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);train_editions=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);te=ok&(mo==month)
        n=len(np.unique(edition[train]))
        if train.sum()<90 or n<15 or not te.any(): continue
        adj|=te;train_editions.append(n)
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,source_pins=src,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      qualified_editions=len(at),eligible_editions=len(np.unique(edition[ok])),adjusted_editions=len(np.unique(edition[adj])),
      min_train_editions=min(train_editions),changed_vs_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,edition=edition,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

