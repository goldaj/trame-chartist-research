"""Shallow non-linear control for NESTSPAN."""
from sklearn.tree import DecisionTreeRegressor
from research.token_grammar.nestspan_h1 import source,token,check
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="3451cda96da711584a76ad90a3de4dc872cc855d"
SEED=20261208
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);lo,hi,r,ok=source(ht,hx,t-tr.H1)
    x=token(lo,hi);f=token(lo,hi,True)
    den=np.maximum(np.median(hi-lo,1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip((hi-lo).mean(1)/den,0,4)/4,
            np.clip((hi[:,-1]-lo[:,-1])/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],width=np.c_[m,f],ridge=np.c_[m,x],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    roots={k:[] for k in ("cross","width","margins")}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items():
            if kn=="ridge":
                pred[kn][ev]=tr.fit(v,q,y,train,ev)
                continue
            mdl=DecisionTreeRegressor(max_depth=2,min_samples_leaf=300,random_state=SEED)
            mdl.fit(v[train],y[train]-q[train])
            m0=mdl.predict(v[train]).mean()
            pred[kn][ev]=np.clip(q[ev]+.5*(mdl.predict(v[ev])-m0),0,1)
            roots[kn].append(int(mdl.tree_.feature[0]))

    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      first_split={k:{str(a):v.count(a) for a in sorted(set(v))} for k,v in roots.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
