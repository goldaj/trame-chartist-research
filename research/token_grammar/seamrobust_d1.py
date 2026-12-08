"""D1-618: phase-robust reading of four-hour seams."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="18db2846aed15c4c93063565375b341b474808f5"
def phase(a):
    ix=np.arange(12)[None,:]+np.arange(4)[:,None]
    return np.sign(a[:,:,ix].reshape(len(a),2,4,3,4).sum(-1))
def robustness(p):
    return np.c_[(p==p[:,:,:1]).all(-1).mean(2),
        (p[:,:,:,-1]==p[:,:,:1,-1]).mean(2),np.sign(p[:,:,:,-1].sum(2))]
def check():
    a=np.ones((1,2,16),dtype=int);a[:,:,8:]=-1
    p=phase(a)
    for k in range(4):
        np.testing.assert_equal(p[:,:,k],np.sign(a[:,:,k:k+12].reshape(1,2,3,4).sum(-1)))
    r=np.roll(a,3,axis=-1);assert a.sum()==r.sum()
    assert np.any(robustness(p)!=robustness(phase(r)))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(phase(word(f)),phase(word(g)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);x=word(i);b,z=x.transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    f=phase(x);anchor=f[:,:,0].reshape(len(t),6);perm=np.random.default_rng(20261208).permutation(16)
    a=robustness(f);r=robustness(phase(x[:,:,perm]))
    fs=dict(cross=np.c_[m,anchor,a],scrambled=np.c_[m,anchor,r],phase0=np.c_[m,anchor],margins=m)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      width={k:v.shape[1] for k,v in fs.items()},
      changed_features_by_permutation=int(np.any(a!=r,axis=1).sum()),
      both_fully_robust=int(np.sum((a[adj,:2]==1).all(1))),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
