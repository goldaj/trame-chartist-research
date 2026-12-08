from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="97cff9d0d219f7a885bf028684ad0ba8904dc380"
def glyph(x):
    return np.c_[(x[:,1:]*x[:,:-1]==1).mean(1),(x[:,1:]*x[:,:-1]==-1).mean(1),x[:,-3:].mean(1)]
def encode(a):
    op,hi,lo,cl=np.round(a[:,-8:,:4],12).transpose(2,0,1)
    body=np.abs(op-cl);wick=np.maximum(hi-lo-body,0)
    x=np.sign(np.round(np.diff(body),12));y=np.sign(np.round(np.diff(wick),12))
    z=np.where(x*y<0,x,0)
    w=np.c_[z[:,:1],np.roll(z[:,1:-1],2,axis=1),z[:,-1:]]
    for k in (-1,0,1):np.testing.assert_equal((z==k).sum(1),(w==k).sum(1))
    m=np.c_[(z==1).mean(1),(z==-1).mean(1),(x==1).mean(1),(y==1).mean(1)]
    return m,glyph(z),glyph(w)
def fixture():
    x=np.array([[0,0,0,1,1,-1,0]])
    y=np.c_[x[:,:1],np.roll(x[:,1:-1],2,axis=1),x[:,-1:]]
    np.testing.assert_equal(np.sort(x,axis=1),np.sort(y,axis=1))
    assert not np.array_equal(glyph(x),glyph(y))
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
      repeat=int((z[adj,0]>0).sum()),opposite=int((z[adj,1]>0).sum()),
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
