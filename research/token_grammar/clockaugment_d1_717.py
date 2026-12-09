"""D1-717: controlled hour-shift consistency for end-of-day tokens."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.extremeshead_d1_708 import feature,check
PROTOCOL="304e6081aac496f42b172b8e3250b2c5fc46aa10"
SHIFTS=(0,1,2,4,8)
def clockfit(x,y,lam,single=False):
    m=x[:,0] if single else x.mean(1)
    d=(x-x.mean(1,keepdims=True)).reshape(-1,x.shape[2])
    return np.linalg.solve(m.T@m/len(m)+lam*d.T@d/len(d)+.1*np.eye(x.shape[2]),m.T@y/len(m))
def pooledfit(x,y):
    a=x.reshape(-1,x.shape[2]);b=np.repeat(y,x.shape[1])
    return np.linalg.solve(a.T@a/len(a)+.1*np.eye(a.shape[1]),a.T@b/len(a))
def run(out):
    check();root=Path(".");folder=root/"input"
    z=np.sin(np.arange(100)).reshape(5,5,4);y=np.arange(5.)
    np.testing.assert_allclose(clockfit(z,y,1),pooledfit(z,y),atol=1e-12)
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY
    xs=[];os=[]
    for h in SHIFTS:
        a,b=gather(ht,hx,end-h*tr.H1,24)
        xs.append(feature(a));os.append(b)
    x=np.stack(xs,axis=1);ok=np.all(os,axis=0)
    pred={k:q.copy() for k in ("base","cross","mean","augment","single")}
    diff={k:np.zeros(len(t)) for k in pred if k!="base"}
    mo=tr.month(t);adj=np.zeros(len(t),bool);err=0.
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<end[ev].min()
        adj|=ev
        m=x[train].mean(1);mu=m.mean(0);sd=np.maximum(1.,m.std(0))
        a=(x[train]-mu)/sd;b=(x[ev]-mu)/sd;yq=y[train]-q[train]
        for k,r,f in (("cross",4,False),("augment",1,False),("mean",0,False),("single",0,True)):
            l=clockfit(a,yq,r,f);s=.5*(b@l)
            pred[k][ev]=np.clip(q[ev]+s[:,0],0,1)
            diff[k][ev]=abs(s[:,0]-s[:,-1])
            if k=="augment":
                err=max(err,float(abs(l-pooledfit(a,yq)).max()))
                assert err<1e-12
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      augmentation_equivalence_max_error=err,causal_view_lags=SHIFTS,
      mean_abs_adjustment_view_difference={k:float(v[adj].mean()) for k,v in diff.items()},
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
