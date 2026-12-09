"""D1-661: known weekend seams inform a fixed-chart grammar."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="e65613525d61ec44119ee8a5848f234d9fd5cd8f"
def calendar(o):
    d=(o//tr.DAY+3)%7
    return 2*(d>=5).astype(int)+((d-1)%7>=5)
def fields(x,o):
    w=word(x);g=w.reshape(-1,2,4,4)
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    z=calendar(o);k=np.eye(4)[z]
    alt=np.eye(4)[calendar(o-2*tr.DAY)]
    stem=w[:,:,-4:].mean(2)
    s=np.c_[m,k]
    def cross(k):
        return np.c_[s,(stem[:,:,None]*k[:,None,1:]).reshape(-1,6)]
    return dict(cross=cross(k),rotated=cross(alt),margins=s),z
def check():
    t=np.arange(7)*tr.DAY
    np.testing.assert_equal(calendar(t),[0,0,2,3,1,0,0])
    np.testing.assert_equal(calendar(t),calendar(t+7*tr.DAY))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();u,_=fields(f,o);v,_=fields(g,o)
    for k in u:np.testing.assert_equal(u[k],v[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);fs,group=fields(x,t-tr.DAY)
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
            counts_by_regime=np.bincount(group[adj],minlength=4).tolist(),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

