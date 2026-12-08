from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar.lexicalweave_h1 import encode,check as check_base
PROTOCOL="b8099408e7d791f630d8e59f07af1d5c48f1893c"
def bits(x,q,y,trn,ev):
    a=x[trn];mu=a.mean(0);sd=np.maximum(1.,a.std(0))
    u=(a-mu)/sd;v=(x[ev]-mu)/sd
    g=u.T@u/len(u);h=(u.T@(y[trn]-q[trn]))/len(u)
    e,J=np.linalg.eigh(g)
    keep=e>1e-12
    e=e[keep][::-1];J=J[:,keep][:,::-1]
    zu,zv=u@J,v@J
    source_errors=(np.max(abs((zu@J.T-u)*sd)),np.max(abs((zv@J.T-v)*sd)))
    p=J.T@h
    d=.1*np.maximum(e,.01)
    def finish(c): return np.clip(q[ev]+.5*c,0,1)
    result=dict(exact=finish(zv@(p/(e+.1))),cross=finish(zv@(p/(e+d))),
        top8=finish(zv[:,:8]@(p[:8]/(e[:8]+d[:8]))))
    return result,source_errors,len(e),float(e[:8].sum()/max(e.sum(),1e-14))
def check():
    check_base()
    x=np.array([[0,0,0],[1,1,0],[2,2,0],[3,3,7]],float)
    y=np.array([0,1,1,1]);q=np.full(4,.5);z=np.arange(4)<3
    a,e,r,_=bits(x,q,y,z,~z)
    assert e[0]<1e-12 and e[1]==7 and r==1
    np.testing.assert_allclose(a["exact"],tr.fit(x,q,y,z,~z),atol=1e-12)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=gather(ht,hx,end,16);_,x,_,_=encode(a)
    pred={k:q.copy() for k in ("base","cross","top8","exact","ridge")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);errs=[];ranks=[];ratios=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
        b,e,r,ratio=bits(x,q,y,train,ev);errs.append(e);ranks.append(r);ratios.append(ratio)
        for k,v in b.items():pred[k][ev]=v
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    diff=float(abs(pred["exact"]-pred["ridge"]).max())
    assert diff<1e-10
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      reconstruction_max_train_monitor=np.max(errs,axis=0).tolist(),
      fold_ranks=[int(v) for v in ranks],median_variance_top8=float(np.median(ratios)),
      min_variance_top8=float(min(ratios)),max_exact_probability_delta=diff,
      exact_decisions_vs_ridge=int(((pred["exact"]>p)!=(pred["ridge"]>p)).sum()),
      decisions_vs_ridge=int(((pred["cross"]>p)!=(pred["ridge"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
