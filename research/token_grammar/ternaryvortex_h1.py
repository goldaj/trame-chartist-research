"""H1-707: ternary circulation across candle voices."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="c8215582b66ef3c3b59441b7107348d6fee96151"
def steps(a,b):
    return ((b-a+1)%3)-1
def weave(a,b):
    d=steps(a[:,:-1],b[:,1:])
    return np.c_[d.mean(1),abs(d).mean(1)]
def fields(x):
    b,w=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            w.mean(1),abs(w).mean(1),w[:,-4:].mean(1),abs(w[:,-4:]).mean(1)]
    r=np.roll(w,3,axis=1)
    return dict(cross=np.c_[m,weave(b,w),weave(w,b)],
          same=np.c_[m,weave(b,b),weave(w,w)],rotated=np.c_[m,weave(b,r),weave(r,b)],margins=m)
def check():
    s=np.array([[-1,0,1,-1]])
    np.testing.assert_equal(weave(s,s),[[1.,1.]])
    np.testing.assert_equal(weave(s[:,::-1],s[:,::-1]),[[-1.,1.]])
    np.testing.assert_equal(steps(s,s),np.zeros_like(s))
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
      any_nonzero_drift=int((fs['cross'][adj,8::2]!=0).any(1).sum()),
      feature_rows_changed={k:int(np.any(v[adj,8:]!=fs["cross"][adj,8:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
