"""H1-801: controlled penalty against disagreement of two venue views."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.ethteacher_h1_798 import desc,check
from research.token_grammar.venueglyph_h1 import tape,window
from research.token_grammar.wickchoir import read,summary
PROTOCOL="3fe4f5a5125baf50ad000f6dfad1f6f033445930"
def fit(a,b,y,first=False,weight=0):
    m=(a+b)*.5;u=a if first else m;d=(a-b)*.5
    i=.1*np.eye(a.shape[1])
    return np.linalg.solve((u.T@u+weight*(d.T@d))/len(a)+i,u.T@y/len(a))
def duplicate(a,b,y):
    u=np.r_[a,b];v=np.r_[y,y]
    return np.linalg.solve(u.T@u/len(v)+.1*np.eye(u.shape[1]),u.T@v/len(v))
def run(out):
    check();root=Path(".");folder=root/"input"
    x=np.arange(21,dtype=float).reshape(7,3);z=np.sin(x);y=np.cos(x[:,0])
    np.testing.assert_allclose(fit(x,z,y,weight=1),duplicate(x,z,y),atol=1e-12)
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-3*tr.H1
    x,a=source(ht,hx,end);tp,pins,invalid=tape(root/"crossvenue02")
    v,b=window(end,tp,16);ok=a&b
    x=desc(x);z=desc(np.log(np.where(b[:,None,None],v[:,::-1,:],1.)))
    pred={k:q.copy() for k in ("base","cross","mean","augment","bitstamp")}
    diff={k:np.zeros(len(t)) for k in pred if k!="base"}
    mo=tr.month(t);adj=np.zeros(len(t),bool);err=0.
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==h)
        if train.sum()<720 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        m=(x[train]+z[train])*.5;mu=m.mean(0);sd=np.maximum(1.,m.std(0))
        a,b=((xx[train]-mu)/sd for xx in (x,z));v=(x[ev]-mu)/sd;w=(z[ev]-mu)/sd
        yq=y[train]-q[train]
        for k,r,f in (("cross",4,False),("augment",1,False),("mean",0,False),("bitstamp",0,True)):
            l=fit(a,b,yq,f,r);s=v@l
            pred[k][ev]=np.clip(q[ev]+.5*s,0,1);diff[k][ev]=abs(.5*(s-w@l))
            if k=="augment":
                err=max(err,float(abs(l-duplicate(a,b,yq)).max()))
                assert err<1e-12
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_pins=pins,binance_invalid_rows=invalid,augmentation_equivalence_max_error=err,
      mean_abs_adjustment_view_difference={k:float(v[adj].mean()) for k,v in diff.items()},
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
