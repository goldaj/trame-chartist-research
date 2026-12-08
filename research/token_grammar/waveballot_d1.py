"""Fixed small random Fourier decoder for the RANGEBALLOT representation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rangeballot_d1 import source,glyph,check as check_base
PROTOCOL="c53d3af91222a450e9f3ccc2bada67aaaf831f92"
SEED=20261208
def waves(x,train,w):
    offset=x[train].mean(0);scale=np.maximum(.1,x[train].std(0))
    z=np.clip((x-offset)/scale,-4,4)@w[:x.shape[1]]/np.sqrt(x.shape[1])
    return np.c_[np.sin(z),np.cos(z)]/np.sqrt(w.shape[1])
def check():
    check_base()
    x=np.arange(20.).reshape(10,2)
    train=np.arange(len(x))<6;w=np.ones((2,12))
    y=waves(x,train,w)
    x[~train]*=50
    np.testing.assert_equal(y[train],waves(x,train,w)[train])
    np.testing.assert_allclose((y*y).sum(1),1)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY)
    z=glyph(a);f=glyph(a,True)
    ret=np.sign(np.round(np.log(a[:,:,3]/a[:,:,0]),12))
    span=np.log(a[:,:,1]/a[:,:,2])
    rel=np.clip(span/np.maximum(np.median(span,axis=1,keepdims=True),1e-14),0,4)/4
    m=np.c_[ret.mean(1),ret[:,-1],rel.mean(1),rel[:,-1]]
    full=np.c_[m,z]
    obs=dict(cross=full,wave_margins=m,linear=full,margins=m)
    w=np.random.default_rng(SEED).normal(size=(full.shape[1],12))
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items():
            xx=waves(v_,train,w) if kn in ("cross","wave_margins") else v_
            pred[kn][ev]=tr.fit(xx,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      gaussian_projection_sha256=sha256(w.tobytes()).hexdigest(),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
