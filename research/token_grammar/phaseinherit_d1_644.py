"""D1-644: the phase chosen from two past days acts on a third."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="8a3ac2eb0ab4e8280107ce3f549147e991cb3b3b"
def rotate(s):
    return np.stack([np.roll(s,i,axis=2) for i in (0,4,8,12)],axis=1)
def pick(a,b):
    return np.count_nonzero(rotate(a)!=b[:,None],axis=(2,3)).argmin(1)
def pack(a,b):
    return np.c_[(a*b).mean(2),(a==b).mean(2)]
def fields(a,b,c):
    phase=pick(a,b);r=rotate(b);rows=np.arange(len(b))
    q,k=c.transpose(1,0,2)
    m=np.c_[q.mean(1),abs(q).mean(1),q[:,-4:].mean(1),abs(q[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1)]
    return dict(cross=np.c_[m,pack(r[rows,phase],c)],opposite=np.c_[m,pack(r[rows,(phase+2)%4],c)],
          fixed=np.c_[m,pack(b,c)],margins=m),phase
def check():
    w=np.zeros((2,2,16),dtype=int);w[0,0,2]=-1;w[0,1,7]=1
    v=rotate(w)[:,1];np.testing.assert_equal(pick(w,v),[1,0])
    _,p=fields(w,v,w);_,q=fields(w,v,-w);np.testing.assert_equal(p,q)
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[75]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[74:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);k,kok=source(ht,hx,end-tr.DAY);g,gok=source(ht,hx,end-2*tr.DAY);ok&=kok&gok;fs,phase=fields(word(g),word(k),word(x))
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
            phase_counts=np.bincount(phase[adj],minlength=4).tolist(),feature_rows_changed={k:int(np.any(v[adj,8:]!=fs["cross"][adj,8:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

