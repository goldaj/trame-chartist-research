"""D1-553: a moving dictionary marks the first out-of-language triplet."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="012c4c1c8e196912f088e31ca22943e5d39dcb5b"
def words(s):
    v=np.lib.stride_tricks.sliding_window_view(s,3,axis=1)
    code=(v>0)@np.array([4,2,1])
    return np.where((v!=0).all(2),code,-1)
def parse(s):
    p=words(s[:,:8]);f=words(s[:,8:])
    # Shift the word's three positions, not the clock or suffix.
    rot=np.where(p>=0,((p<<1)&7)|(p>>2),-1)
    def marks(d):
        unseen=(f>=0)&~(f[:,:,None]==d[:,None,:]).any(2)
        closed=unseen.any(1);idx=unseen.argmax(1)
        tail=np.where(closed,s[np.arange(len(s)),10+idx],0)
        return np.c_[unseen.mean(1),np.where(closed,(idx+3)/8,0),tail,closed],unseen
    div=np.stack([(p==i).any(1) for i in range(8)]).mean(0)
    m=np.c_[s[:,:8].mean(1),s[:,8:].mean(1),div]
    a,u=marks(p);b,v=marks(rot)
    return m,a,b,u,v
def encode(x):
    return parse(np.sign(np.round(x[:,:,3]-x[:,:,0],12)).astype(int))
def check():
    s=np.array([[0,0,0,0,0,-1,1,1,1,1,-1,1,-1,-1,-1,-1]])
    m,a,b,u,v=parse(s)
    assert u[0,0] and not v[0,0] and a[0,1]==3/8 and b[0,1]==4/8
    s[:,11:]*=-1
    np.testing.assert_equal(parse(s)[1][:,1:],a[:,1:])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,opened,closed=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      unseen_triplets=int(opened[adj].sum()),witness_unseen_triplets=int(closed[adj].sum()),open_tails=int((~opened[adj].any(1)).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
