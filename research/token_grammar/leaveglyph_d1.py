from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="63bf12ce08b132e9b58e5eab090a2e50cc54eb4c"
def turns(p):
    x=np.sign(np.round(np.diff(p,axis=1),12))
    return (x[:,1:]*x[:,:-1]<0).sum(1)
def pack(e):
    return np.c_[abs(e[:,:7]).mean(1),abs(e[:,7:]).mean(1),(e[:,:7]!=0).mean(1),(e[:,7:]!=0).mean(1)]
def encode(a):
    p=a[:,:,3];r=np.round(np.diff(p,axis=1),12);b=turns(p)
    e=np.stack([turns(np.delete(p,i,axis=1))-b for i in range(1,15)],axis=1)
    w=abs(r).sum(1);ratio=np.divide(r.sum(1),w,out=np.zeros(len(r)),where=w>0)
    return np.c_[b/14,np.sign(r[:,-1]),ratio,np.sign(r).mean(1)],pack(e),pack(np.roll(e,3,axis=1))
def fixture():
    x=np.zeros((1,16,4));x[0,2,3]=1
    y=x.copy();y[0,2,3]=0;y[0,12,3]=1
    a,b,_=encode(x);c,d,_=encode(y)
    np.testing.assert_equal(a,c);assert not np.array_equal(b,d)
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
