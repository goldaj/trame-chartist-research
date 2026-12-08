"""H1-731: add odd or even fixed nonlinear features before Ridge."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="1fa1f2008f30de0e1429ac5f84e7f1679e3c685d"
rng=np.random.default_rng(20261209)
W=rng.normal(0,.25,(16,16)); B=rng.normal(0,.25,16)
def fn(x):
    return np.tanh(x@W+B)
def mirrored(x):
    return np.c_[-x[:,:8],x[:,8:]]
def banks(x):
    a=fn(x);b=fn(mirrored(x))
    return (a-b)/2,(a+b)/2,a
def fields(x):
    w=word(x).reshape(-1,2,4,4)
    m=np.c_[w.mean(3).reshape(-1,8),abs(w).mean(3).reshape(-1,8)]
    odd,even,base=banks(m)
    return dict(cross=np.c_[m,odd],even=np.c_[m,even],mixed=np.c_[m,base],margins=m)
def check():
    x=np.arange(128,dtype=float).reshape(8,16)/100
    a,b,c=banks(x);d,e,_=banks(mirrored(x))
    np.testing.assert_array_equal(a,-d);np.testing.assert_array_equal(b,e)
    np.testing.assert_allclose(a+b,c,atol=1e-15)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,16:]!=fs["cross"][adj,16:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

