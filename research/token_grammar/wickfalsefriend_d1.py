from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="39ea06d5ee460b431791c8d81b8118a09c339612"
def wick(op,hi,lo,cl):
    return np.round((hi-np.maximum(op,cl))-(np.minimum(op,cl)-lo),12)
def signs(a):
    op,hi,lo,cl=np.round(a[:,:,:4],12).reshape(len(a),4,4,4).transpose(3,0,1,2)
    x=np.sign(np.round(wick(op,hi,lo,cl).sum(2),12))
    y=np.sign(wick(op[:,:,0],hi.max(2),lo.min(2),cl[:,:,-1]))
    return x,y
def glyph(x,y):
    s=x*y
    return np.c_[(s==1).mean(1),(s==-1).mean(1),((s==-1)*y).mean(1)]
def encode(a):
    x,y=signs(a)
    m=np.c_[x.mean(1),y.mean(1),(x==0).mean(1),(y==0).mean(1),y[:,-1]]
    return m,glyph(x,y),glyph(x,np.roll(y,1,axis=1))
def fixture():
    x=np.tile(np.array([[10,11,9,9],[9,10,0,0],[0,9,0,8],[8,11,8,10]]),(1,4,1))
    a,b=signs(x)
    np.testing.assert_equal(a,[[1]*4]);np.testing.assert_equal(b,[[-1]*4])
    np.testing.assert_equal(glyph(a,b),[[0,1,-1]])
    np.testing.assert_equal(encode(x),encode(x+9))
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
      some_agreement=int((z[adj,0]>0).sum()),some_contradiction=int((z[adj,1]>0).sum()),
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
