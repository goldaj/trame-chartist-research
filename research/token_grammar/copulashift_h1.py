from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="0126f4f7a926506718ccb21f93dd7df6025406b7"
def glyph(a,b):
    def cov(x,y):
        return (x*y).mean(1)-x.mean(1)*y.mean(1)
    return np.c_[cov(a,b),cov(np.sign(a),np.sign(b)),cov(a[:,4:],b[:,4:])-cov(a[:,:4],b[:,:4])]
def encode(a):
    op,hi,lo,cl=a.transpose(2,0,1)
    r=np.round(hi-lo,12)
    z=np.stack([cl-op,hi-np.maximum(op,cl)-np.minimum(op,cl)+lo],axis=2)
    z=np.divide(np.round(z,12),r[:,:,None],out=np.zeros_like(z),where=r[:,:,None]>0)
    d=np.sign(np.round(z[:,8:,None,:]-z[:,None,:8,:],12)).mean(2)
    x,y=d[:,:,0],d[:,:,1]
    return np.c_[d.mean(1),abs(d).mean(1)],glyph(x,y),glyph(x,np.roll(y,3,axis=1))
def fixture():
    x=np.array([[.25]*4+[-.75]*4]);u=np.roll(x,3,axis=1)
    assert x.mean()==u.mean() and abs(x).mean()==abs(u).mean()
    assert glyph(x,x)[0,0]!=glyph(x,u)[0,0]
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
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
