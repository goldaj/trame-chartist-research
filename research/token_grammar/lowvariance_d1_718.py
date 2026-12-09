"""D1-718: high, mid, and low variance bases at equal capacity."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.extremeshead_d1_708 import feature,check
PROTOCOL="e0c7fc7d15e40b72dc332b789875ab0f89551440"
def predict(x,e,y):
    f=np.linalg.solve(x.T@x/len(x)+.1*np.eye(x.shape[1]),x.T@y/len(x))
    return e@f
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=gather(ht,hx,t-tr.DAY,24);x=feature(a)
    pred={k:q.copy() for k in ("base","cross","middle","low","all","original")}
    mo=tr.month(t);adj=np.zeros(len(t),bool);err=0.
    ta=np.zeros(3);te=np.zeros(3);ntr=0;nev=0
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        trn=ok&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if trn.sum()<90 or not ev.any():continue
        assert t[trn].max()<t[ev].min()
        adj|=ev
        mu=x[trn].mean(0);z=x[trn]-mu;u=x[ev]-mu;yq=y[trn]-q[trn]
        val,vec=np.linalg.eigh(z.T@z/len(z));idx=np.argsort(val)[::-1];vec=vec[:,idx]
        a=z@vec;b=u@vec
        for kn,j in (("cross",slice(0,4)),("middle",slice(4,8)),("low",slice(8,12)),("all",slice(None))):
            pred[kn][ev]=np.clip(q[ev]+.5*predict(a[:,j],b[:,j],yq),0,1)
        pred["original"][ev]=np.clip(q[ev]+.5*predict(z,u,yq),0,1)
        err=max(err,float(abs(pred["original"][ev]-pred["all"][ev]).max()))
        assert err<1e-12
        cv=lambda a:(a*a).sum(0).reshape(3,4).sum(1)
        ta+=cv(a);te+=cv(b);ntr+=len(z);nev+=len(u)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    assert np.array_equal(pred["original"]>p,pred["all"]>p)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      full_basis_difference_max=err,train_variance_shares=(ta/ta.sum()).tolist(),
      eval_squared_reconstruction_energy_shares=(te/te.sum()).tolist(),
      train_origins_summed_over_folds=ntr,eval_origins=nev,
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
