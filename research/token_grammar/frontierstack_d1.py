from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="14495748625fc7a2b09e4a7c6efd855a5a81a86b"
def glyph(x):
    first=x[:,:,None];later=x[:,None,:];after=np.triu(np.ones((16,16),bool),k=1)
    up=~((later>=first)&after).any(2)
    down=~((later<=first)&after).any(2)
    age=np.arange(15,-1,-1)/15
    a,b=up.sum(1),down.sum(1)
    return np.c_[a/16,b/16,(up*age).sum(1)/a,(down*age).sum(1)/b]
def encode(a):
    s=np.round(a[:,:,3],12)
    last=s[:,-1];span=np.ptp(s,axis=1)
    q=np.divide(last-s.min(1),span,out=np.zeros_like(span),where=span>0)
    m=np.c_[np.sign(last[:,None]-s[:,:-1]).mean(1),q,last-s[:,0],span]
    w=np.concatenate((s[:,:1],np.roll(s[:,1:-1],3,axis=1),s[:,-1:]),axis=1)
    np.testing.assert_equal(np.sort(s,axis=1),np.sort(w,axis=1))
    return m,glyph(s),glyph(w)
def fixture():
    x=np.arange(16)[None,:].copy()
    y=np.c_[x[:,:1],x[:,1:-1][:,::-1],x[:,-1:]]
    np.testing.assert_equal(np.sort(x,axis=1),np.sort(y,axis=1))
    assert glyph(x)[0,1]>glyph(y)[0,1] and x[0,-1]==y[0,-1]
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mean_open_high=float(16*z[adj,0].mean()),mean_open_low=float(16*z[adj,1].mean()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
