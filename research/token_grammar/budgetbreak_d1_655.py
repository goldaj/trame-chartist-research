"""D1-655: prior-day volume fixes boundaries before the current phrase."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="4a80b1347fee5d1a2709fefe2318af5b845a01e6"
def spans(t,x,end):
    want=end[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    return x[i,4],(t[i]==want).all(1)
def cut(v,budget):
    hit=(np.cumsum(v,axis=1)>=budget[:,None])&(budget[:,None]>0)
    return np.where(hit.any(1),hit.argmax(1)+1,16)
def pack(w,c):
    a=np.arange(16)[None,:]<c[:,None]
    p=w*a[:,None,:];q=w*(~a[:,None,:]);d=np.maximum(16-c,1)
    return np.c_[p.sum(2)/c[:,None],abs(p).sum(2)/c[:,None],
                 q.sum(2)/d[:,None],abs(q).sum(2)/d[:,None],c/16,(16-c)/16]
def fields(x,v,p):
    w=word(x);g=w.reshape(-1,2,4,4)
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    b=p.sum(1)/2
    cuts=dict(cross=cut(v,b),prior_clock=cut(p,b),fixed=np.full(len(v),8))
    return {k:np.c_[m,pack(w,c)] for k,c in cuts.items()},cuts
def check():
    v=np.ones((3,16));b=np.array([5.,17.,0.]);k=cut(v,b)
    np.testing.assert_equal(k,[5,16,16]);np.testing.assert_equal(k,cut(v*8,b*8))
    v[0,5:]=888
    np.testing.assert_equal(k,cut(v,b))
    p=pack(np.ones((3,2,16)),k)
    np.testing.assert_equal(p[1:,-5:],np.zeros((2,5))+[0,0,0,1,0])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,g=spans(t,x,o);x[54:,4]*=10;ff,gg=spans(t,x,o)
    assert g.all() and gg.all();np.testing.assert_equal(f,ff)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);v,g=spans(ht,hx,end);prev,b=spans(ht,hx,end-tr.DAY);ok&=g&b;fs,cuts=fields(x,v,prev)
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
            durations={k:np.bincount(v[adj],minlength=17).tolist() for k,v in cuts.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

