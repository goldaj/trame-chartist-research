"""Verify the effective compact Ridge penalty of H1-498's redundant fields."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.seamword_h1 import pack, source, check as check_source
PROTOCOL="854e9b5aaf2c5dba19adc5134b630939bb9ca6db"
A=np.c_[np.eye(6)[:,:4],np.eye(6)[:,2]-np.eye(6)[:,4],
        np.eye(6)[:,3]-np.eye(6)[:,5],np.eye(6)[:,4:]]
G=np.linalg.inv(A@A.T)
def fit(x,q,y,trn,ev,penalty):
    mu=x[trn].mean(0);u=x[trn]-mu;v=x[ev]-mu
    f=np.linalg.solve(u.T@u/len(u)+.1*penalty,u.T@(y[trn]-q[trn])/len(u))
    return np.clip(q[ev]+.5*v@f,0,1)
def check():
    check_source()
    rng=np.random.default_rng(20261208)
    x=rng.uniform(-.25,.25,(100,6));q=np.full(100,.5);y=x[:,4]>0
    trn=np.arange(len(x))<80;ev=~trn
    p=fit(x,q,y,trn,ev,G);z=fit(x@A,q,y,trn,ev,np.eye(8))
    np.testing.assert_allclose(p,z,atol=1e-14)
    v=fit(x,q,y,trn,ev,np.eye(6));assert abs(v-p).max()>1e-4
    o,_=np.linalg.qr(rng.normal(size=(6,6)))
    np.testing.assert_allclose(v,fit(x@o,q,y,trn,ev,np.eye(6)),atol=1e-14)
    y[ev]=~y[ev]
    np.testing.assert_equal(p,fit(x,q,y,trn,ev,G))
def run(out):
    check();folder=Path("input");prior=Path("exotic498/a/private_predictions.npz")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0);b=cl-op;g=op[:,1:]-cl[:,:-1]
    m,x=pack(b,g);compact=np.c_[m,x[:,2:]];full=np.c_[m,x]
    np.testing.assert_allclose(compact@A,full,atol=1e-14)
    assert abs(full).max()<=1.+1e-14 and abs(compact).max()<=1.+1e-14
    pred={k:q.copy() for k in ("base","cross","long","isotropic")}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        pred["cross"][ev]=fit(compact,q,y,train,ev,G)
        pred["long"][ev]=tr.fit(full,q,y,train,ev)
        pred["isotropic"][ev]=tr.fit(compact,q,y,train,ev)
    with np.load(prior,allow_pickle=False) as a:
        for k,v in (("t",t),("y",y),("prior",p),("base",q),("adjustable",adj),
                    ("cross",pred["long"]),("outside",pred["isotropic"])):
            np.testing.assert_array_equal(a[k],v)
    diff=float(abs(pred["long"]-pred["cross"]).max())
    assert diff<1e-12
    np.testing.assert_equal(pred["long"]>p,pred["cross"]>p)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,source_prediction_sha256=sha256(prior.read_bytes()).hexdigest(),
      compact_dim=6,long_dim=8,map_rank=int(np.linalg.matrix_rank(A)),penalty_eigenvalues=np.linalg.eigvalsh(G).tolist(),
      equivalent_max_probability_diff=diff,isotropic_max_probability_diff=float(abs(pred["isotropic"]-pred["cross"]).max()),
      decision_diff_isotropic=int(((pred["isotropic"]>p)!=(pred["cross"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
