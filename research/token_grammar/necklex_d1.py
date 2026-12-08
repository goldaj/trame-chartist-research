"""Hierarchical empirical residual decoder for daily necklace words."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source
from research.token_grammar.necklace_d1 import words,check as check_words
PROTOCOL="058859c62400e2565e17bf043fdda2c27c162489"
def table(raw,neck,residual,train,ev):
    def stats(x):
        return np.bincount(x[train],minlength=256),np.bincount(x[train],weights=residual[train],minlength=256)
    n,s=stats(neck);k,b=stats(raw);b0=s[neck[ev]]/(n[neck[ev]]+24)
    return dict(cross=np.where(k[raw[ev]]==0,b0,(b[raw[ev]]+24*b0)/(k[raw[ev]]+24)),
                exact=b[raw[ev]]/(k[raw[ev]]+24),collar=b0),k[raw[ev]]==0,n[neck[ev]]>0
def check():
    check_words()
    raw=np.array([1,2,1,4]);neck=np.ones(4,int);r=np.array([.5,-.4,1.,1.])
    train=np.array([True,True,False,False])
    x,miss,seen=table(raw,neck,r,train,~train)
    assert miss.tolist()==[False,True] and seen.all()
    assert x["cross"][1]==x["collar"][1] and x["exact"][1]==0
    assert x["cross"][0]>x["collar"][0]
    r[~train]*=-10
    y,*_=table(raw,neck,r,train,~train)
    for k in x: np.testing.assert_equal(x[k],y[k])
def run(out):
    check();folder=Path("input");prior=Path("daily417/a/private_predictions.npz")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    raw,neck,*_=words(r.reshape(-1,8,2).sum(2)>0)
    with np.load(prior,allow_pickle=False) as a:
        for k,v in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(a[k],v)
        archived=a["adjustable"];m=a["margins"];ridge=a["cross"]
    pred=dict(base=q.copy(),ridge=ridge,margins=m,**{k:q.copy() for k in ("cross","exact","collar")})
    adj=np.zeros(len(t),bool);mo=tr.month(t);miss=found=0
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        obs,unknown,known=table(raw,neck,y-q,train,ev)
        miss+=int(unknown.sum());found+=int((unknown&known).sum())
        for kn,z in obs.items(): pred[kn][ev]=np.clip(m[ev]+.5*z,0,1)
    np.testing.assert_equal(adj,archived)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,source_prediction_sha256=sha256(prior.read_bytes()).hexdigest(),
      coverage=int(ok.sum()),adjustable=int(adj.sum()),unknown_raw=miss,recovered_necklace=found,
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
